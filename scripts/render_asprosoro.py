"""Convert the pinned ProSoRo Abaqus C3D4 templates to displacement-driven MJCF."""

from collections import defaultdict
from pathlib import Path
import hashlib
import json
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import numpy as np


ROOT = Path(__file__).resolve().parents[1] / "asprosoro"
ARCHIVE = ROOT.parent / "assets" / "asprosoro-studio.zip"
DENSITY = 1100.0  # kg/m³, a shared mass assumption for these displacement demos
PLATE = 0.006  # m above the floor
COMMAND_LIMIT = 0.002  # m


def read_template(path, metadata):
    """Read the single, untransformed part, its two boundary sets and linear material."""
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != metadata["sha256"]:
        raise ValueError(f"Source mesh checksum changed: {path.name}")

    nodes, assembly_nodes, elements = {}, {}, []
    node_sets = defaultdict(list)
    material = None
    part = False
    part_count = instance_count = 0
    keyword, options, flags = "", {}, set()
    for line in raw.decode("utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("**"):
            continue
        fields = [field.strip() for field in line.split(",") if field.strip()]
        if line.startswith("*"):
            keyword = fields[0].lower()
            options = dict(field.lower().split("=", 1) for field in fields[1:] if "=" in field)
            flags = {field.lower() for field in fields[1:] if "=" not in field}
            if keyword == "*part":
                part = True
                part_count += 1
            elif keyword == "*end part":
                part = False
            elif keyword == "*instance":
                instance_count += 1
            continue

        if keyword == "*node":
            destination = nodes if part else assembly_nodes
            destination[int(fields[0])] = [float(value) for value in fields[1:]]
        elif keyword == "*element" and part:
            if options.get("type") != "c3d4" or len(fields) != 5:
                raise ValueError(f"Expected first-order tetrahedra in {path.name}")
            elements.append([int(value) for value in fields[1:]])
        elif keyword == "*nset":
            ids = [int(value) for value in fields]
            if "generate" in flags:
                ids = range(ids[0], ids[1] + 1, ids[2])
            node_sets[options["nset"]].extend(ids)
        elif keyword == "*elastic":
            if material is not None:
                raise ValueError(f"Expected one linear material in {path.name}")
            material = [float(value) for value in fields]
        elif keyword == "*instance":
            raise ValueError(f"Unsupported instance transform in {path.name}")

    if part_count != 1 or instance_count != 1 or not nodes or not elements or not material:
        raise ValueError(f"Incomplete Abaqus template: {path.name}")

    indices = {node: index for index, node in enumerate(nodes)}
    points = 0.001 * np.asarray(list(nodes.values()))
    tets = np.asarray([[indices[node] for node in element] for element in elements])
    fixed = {indices[node] for node in node_sets[metadata["fixed"].lower()]}
    driven = {indices[node] for node in node_sets[metadata["driven"].lower()]}
    ref = node_sets["set-rp-1"]
    if not fixed or not driven or fixed & driven or len(ref) != 1:
        raise ValueError(f"Invalid boundary sets in {path.name}")

    young_mpa, poisson = material
    return points, tets, fixed, driven, 0.001 * np.asarray(assembly_nodes[ref[0]]), young_mpa * 1e6, poisson


def numbers(values):
    return " ".join(f"{value:.10g}" for value in values)


def inertial(body, mass):
    ET.SubElement(body, "inertial", pos="0 0 0", mass=f"{mass:.10g}",
                  diaginertia=numbers([mass * 1e-5] * 3))


def make_scene(key, mesh):
    points, tets, fixed, driven, reference, young, poisson = mesh
    volumes = np.abs(np.linalg.det(points[tets[:, 1:]] - points[tets[:, :1]])) / 6
    if (volumes <= 0).any():
        raise ValueError("The source mesh contains a degenerate tetrahedron")
    masses = np.zeros(len(points))
    np.add.at(masses, tets.ravel(), np.repeat(volumes * DENSITY / 4, 4))
    if (masses <= 0).any():
        raise ValueError("The source mesh contains an unused node")

    offset = np.array([0.0, 0.0, PLATE])
    points = points + offset
    reference = reference + offset
    root = ET.Element("mujoco", model=f"asProSoRo {key}")
    ET.SubElement(root, "compiler", angle="radian")
    # The follow-on meshes need a larger solve budget to retain their source elasticity.
    timestep, iterations, tolerance, damping = (
        ("0.002", "150", "0.00001", "0.0002") if key == "cylinder"
        else ("0.004", "1600", "0.0001", "0.0001")
    )
    ET.SubElement(root, "option", timestep=timestep, iterations=iterations, tolerance=tolerance,
                  integrator="discrete", jacobian="sparse", gravity="0 0 0")
    center = points.mean(axis=0)
    ET.SubElement(root, "statistic", center=numbers(center), extent="0.13")
    visual = ET.SubElement(root, "visual")
    ET.SubElement(visual, "global", azimuth="125", elevation="-22")
    defaults = ET.SubElement(root, "default")
    ET.SubElement(defaults, "joint", type="slide", limited="false")
    ET.SubElement(root, "include", file="workbench.xml")
    world = ET.SubElement(root, "worldbody")
    width = np.max(np.abs(points[:, :2]), axis=0) + 0.006
    ET.SubElement(world, "geom", name="base_fixture", type="box", pos="0 0 0.003",
                  size=numbers([*width, 0.003]), rgba=".18 .25 .32 1", contype="0", conaffinity="0")

    driver = ET.SubElement(world, "body", name="reference_anchor", pos=numbers(reference))
    inertial(driver, 0.014 + sum(masses[i] for i in sorted(driven)))
    ET.SubElement(driver, "joint", name="lateral_displacement", axis="1 0 0")
    ET.SubElement(driver, "site", name="anchor_origin", type="sphere", size=".0016",
                  rgba="1 .65 .24 1")

    bodies, vertices = [], []
    for i, point in enumerate(points):
        if i in fixed:
            bodies.append("world")
            vertices.append(point)
        elif i in driven:
            bodies.append("reference_anchor")
            vertices.append(point - reference)
        else:
            name = f"node_{i}"
            node = ET.SubElement(world, "body", name=name, pos=numbers(point))
            inertial(node, masses[i])
            for axis in ("1 0 0", "0 1 0", "0 0 1"):
                ET.SubElement(node, "joint", axis=axis)
            bodies.append(name)
            vertices.append((0, 0, 0))

    deformable = ET.SubElement(root, "deformable")
    flex = ET.SubElement(deformable, "flex", name=key, dim="3", radius=".00025",
                         rgba=".26 .65 .77 1", body=" ".join(bodies),
                         vertex=numbers(np.asarray(vertices).ravel()), element=numbers(tets.ravel()))
    ET.SubElement(flex, "elasticity", young=f"{young:g}", poisson=f"{poisson:g}", damping=damping)
    ET.SubElement(flex, "contact", contype="0", conaffinity="0", selfcollide="none")
    actuator = ET.SubElement(root, "actuator")
    ET.SubElement(actuator, "position", name="lateral_displacement", joint="lateral_displacement",
                  kp="200000", kv="500", ctrllimited="true",
                  ctrlrange=numbers([-COMMAND_LIMIT, COMMAND_LIMIT]))
    keyframe = ET.SubElement(root, "keyframe")
    ET.SubElement(keyframe, "key", name="neutral")
    return root


def binding_sha256(model, flex):
    binding = {
        "flex": {name: flex.attrib[name] for name in ("dim", "body", "vertex", "element")},
        "frames": [body.attrib for body in model.findall("./worldbody/body")],
    }
    return hashlib.sha256(json.dumps(binding, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def render_display_scene(key, model, asset):
    stem = key.replace("-", "_")
    skin_file = ROOT / f"{stem}_display.skn"
    deformable = model.find("deformable")
    flex = deformable.find("flex")
    if binding_sha256(model, flex) != asset["bindingSha256"]:
        raise ValueError(f"Stale display skin for {key}. Rebuild {skin_file.name} for the regenerated flex and body frames.")
    if not skin_file.is_file():
        raise ValueError(f"Missing display skin for {key}: {skin_file.name}")
    if hashlib.sha256(skin_file.read_bytes()).hexdigest() != asset["sha256"]:
        raise ValueError(f"Display skin checksum changed for {key}: {skin_file.name}")
    flex.attrib = {"group": "5", **flex.attrib}
    skin = ET.SubElement(deformable, "skin", name=asset["name"], file=skin_file.name,
                         rgba=".26 .65 .77 1", group="0")
    ET.indent(model, space="  ")
    # Match the published skin tag's compact closing delimiter.
    tag = ET.tostring(skin, encoding="unicode")
    xml = ET.tostring(model, encoding="unicode").replace(tag, tag.replace(" />", "/>", 1), 1)
    return xml + "\n", skin_file


def main():
    sources = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    display = json.loads((ROOT / "display-skins.json").read_text(encoding="utf-8"))
    if sources.keys() != display.keys():
        raise ValueError("Display skin bindings must cover the same follow-on scenes as sources.json")
    assets = {"workbench.xml": ROOT / "workbench.xml", "sources.json": ROOT / "sources.json"}
    scenes = {}
    for key, info in sources.items():
        model = make_scene(key, read_template(ROOT / "source" / f"{key}.inp", info))
        scene = ROOT / f"scene_{key.replace('-', '_')}.xml"
        xml, skin = render_display_scene(key, model, display[key])
        scenes[scene] = xml
        assets[scene.name] = scene
        assets[skin.name] = skin
        assets[f"{info['license']}.txt"] = ROOT / "source" / info["license"]
    for scene, xml in scenes.items():
        scene.write_text(xml, encoding="utf-8")
        print(scene.name)

    with ZipFile(ARCHIVE, "w") as archive:
        for name in sorted(assets):
            item = ZipInfo(name)
            item.external_attr = 0o100644 << 16
            archive.writestr(item, assets[name].read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)


if __name__ == "__main__":
    main()
