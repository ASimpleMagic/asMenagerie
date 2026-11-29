"""Build a smooth-rimmed Origami display skin on the original simulated flex."""

import argparse
import ast
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import struct
import xml.etree.ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import mujoco
import numpy as np


SCENE = "scene_origami.xml"
SKIN = "origami_display.skn"
SUBDIVISIONS = 6
TEAL = ".26 .65 .77 1"
SOURCE_STL = Path("source/original-study/origami/origami.stl")
FLEX_MARKER = '    <flex name="Origami reconstruction"'
DISPLAY_GROUP = ' group="5"'
DISPLAY_SKIN = f'    <skin name="Origami display surface" file="{SKIN}" rgba="{TEAL}" group="0"/>\n'


def source_panels(source):
    """Read the authored triangle layout and project STL corners to its nominal rings."""
    recipe = ast.parse(source.with_name("build_origami.py").read_text())
    rings = next(ast.literal_eval(node.value) for node in recipe.body
                 if isinstance(node, ast.Assign) and any(
                     isinstance(target, ast.Name) and target.id == "RINGS" for target in node.targets))
    stl = source.read_bytes()
    triangles = struct.unpack_from("<I", stl, 80)[0]
    facet_type = np.dtype([("normal", "<f4", 3), ("points", "<f4", (3, 3)), ("attribute", "<u2")])
    assert len(stl) == 84 + triangles * facet_type.itemsize
    vertices = np.frombuffer(stl, dtype=facet_type, count=triangles, offset=84)["points"]
    heights = np.array([ring[0] for ring in rings])
    for index, triangle in enumerate(vertices):
        panel = []
        for x, y, z in triangle:
            ring_id = int(np.argmin(np.abs(heights - z)))
            height, outer, inner, sectors, phase = rings[ring_id]
            radius = float(np.hypot(x, y))
            radius = min((outer, inner), key=lambda r: abs(radius - r))
            phase = np.deg2rad(phase)
            sector_angle = 2 * np.pi / sectors
            azimuth = phase + round((np.arctan2(y, x) - phase) / sector_angle) * sector_angle
            coords = np.array([radius * np.cos(azimuth), radius * np.sin(azimuth), height])
            assert np.allclose(coords, [x, y, z], atol=1e-5, rtol=0)
            panel.append((coords, ring_id, radius, sectors))
        yield index, panel


def shading_group(index, panel):
    ring_ids = {vertex[1] for vertex in panel}
    radii = {vertex[2] for vertex in panel}
    if ring_ids in ({0}, {8}):
        return ("endcap", next(iter(ring_ids)))
    if ring_ids in ({0, 1}, {7, 8}) and len(radii) == 1:
        return ("flange_wall", min(ring_ids), next(iter(radii)))
    return ("fold_panel", index)


def display_mesh(source, base_height):
    points, faces, vertex_ids = [], [], {}
    for index, panel in source_panels(source):
        corners = np.array([corner[0] for corner in panel])
        group = shading_group(index, panel)
        round_radii = {radius for _, _, radius, sectors in panel if sectors == 24}
        arc_indices = {
            radius: [i for i, (_, _, r, sectors) in enumerate(panel) if sectors == 24 and r == radius]
            for radius in round_radii
        }
        lattice = {}
        for i in range(SUBDIVISIONS + 1):
            for j in range(SUBDIVISIONS + 1 - i):
                weights = np.array([SUBDIVISIONS - i - j, i, j], dtype=float) / SUBDIVISIONS
                point = weights @ corners
                # Replace each circular rim chord with an arc. The tangential
                # correction decays to zero away from that edge within its panel.
                for radius, ids in arc_indices.items():
                    fraction = weights[ids].sum()
                    if len(ids) > 1 and fraction > 0:
                        chord = (weights[ids] @ corners[ids, :2]) / fraction
                        point[:2] += fraction * (radius / np.linalg.norm(chord) - 1) * chord
                point = point / 1000 + [0, 0, base_height]
                key = tuple(np.round(point, 12))
                shaded_key = group, key
                if shaded_key not in vertex_ids:
                    vertex_ids[shaded_key] = len(points)
                    points.append(key)
                lattice[i, j] = vertex_ids[shaded_key]
        for i in range(SUBDIVISIONS):
            for j in range(SUBDIVISIONS - i):
                faces.append((lattice[i, j], lattice[i + 1, j], lattice[i, j + 1]))
                if i + j < SUBDIVISIONS - 1:
                    faces.append((lattice[i + 1, j], lattice[i + 1, j + 1], lattice[i, j + 1]))
    return np.asarray(points), np.asarray(faces, dtype=np.int32)


def nearest_shell_weights(points, boundary):
    """Project points onto the original FEM boundary and find triangle barycentrics."""
    triangles = boundary
    origin = triangles[:, 0]
    edge0 = triangles[:, 1] - origin
    edge1 = triangles[:, 2] - origin
    uu = np.sum(edge0 * edge0, axis=1)
    uv = np.sum(edge0 * edge1, axis=1)
    vv = np.sum(edge1 * edge1, axis=1)
    determinant = uu * vv - uv * uv
    assert np.all(determinant > 0)
    all_triangles, all_weights, all_distance = [], [], []
    for start in range(0, len(points), 64):
        batch = points[start:start + 64, None, :]
        delta = batch - origin
        wu = np.einsum("...j,...j->...", delta, edge0)
        wv = np.einsum("...j,...j->...", delta, edge1)
        b = (wu * vv - wv * uv) / determinant
        c = (wv * uu - wu * uv) / determinant
        a = 1 - b - c
        residual = delta - b[..., None] * edge0 - c[..., None] * edge1
        distance = np.sum(residual * residual, axis=-1)
        distance[(a < 0) | (b < 0) | (c < 0)] = np.inf
        weights = np.stack((a, b, c), axis=-1)
        for p, q in ((0, 1), (1, 2), (2, 0)):
            edge = triangles[:, q] - triangles[:, p]
            delta_to_edge = batch - triangles[:, p]
            fraction = np.clip(np.einsum("...j,...j->...", delta_to_edge, edge)
                               / np.sum(edge * edge, axis=1), 0, 1)
            residual = delta_to_edge - fraction[..., None] * edge
            edge_distance = np.sum(residual * residual, axis=-1)
            improved = edge_distance < distance
            distance[improved] = edge_distance[improved]
            weights[improved] = 0
            weights[..., p][improved] = (1 - fraction)[improved]
            weights[..., q][improved] = fraction[improved]
        row = np.arange(len(batch))
        best_face = distance.argmin(axis=1)
        all_triangles.append(best_face)
        all_weights.append(weights[row, best_face])
        all_distance.append(np.sqrt(distance[row, best_face]))
    return np.concatenate(all_triangles), np.concatenate(all_weights), np.concatenate(all_distance)


def bind_skin(model, data, points):
    reference_vertices = data.flexvert_xpos
    surface = model.flex_shell.reshape(-1, 3)
    unique, inverse = np.unique(points, axis=0, return_inverse=True)
    face, weights, distance = nearest_shell_weights(unique, reference_vertices[surface])
    bone_ids = model.flex_vertbodyid[surface[face]]
    # Each endcap is attached entirely to the same original body as its FEM nodes.
    for endpoint in (reference_vertices[:, 2].min(), reference_vertices[:, 2].max()):
        mount_nodes = np.isclose(reference_vertices[:, 2], endpoint, rtol=0, atol=1e-11)
        mount_bodies = np.unique(model.flex_vertbodyid[mount_nodes])
        assert len(mount_bodies) == 1
        is_cap = np.isclose(unique[:, 2], endpoint, rtol=0, atol=1e-11)
        bone_ids[is_cap] = mount_bodies[0]
        weights[is_cap] = [1, 0, 0]
    influences = defaultdict(list)
    for vertex, (ids, ww) in enumerate(zip(bone_ids[inverse], weights[inverse])):
        for bone_id in np.unique(ids):
            weight = float(ww[ids == bone_id].sum())
            if weight > 0:
                influences[int(bone_id)].append((vertex, weight))
    return influences, distance


def binary_skin(model, data, points, faces, influences):
    blocks = [
        struct.pack("<4i", len(points), 0, len(faces), len(influences)),
        points.astype("<f4").tobytes(),
        faces.astype("<i4").tobytes(),
    ]
    for body, entries in sorted(influences.items()):
        name = model.body(body).name.encode("utf-8")
        assert len(name) < 40
        vertex_ids, weights = zip(*entries)
        blocks.extend((
            struct.pack("<40s3f4fi", name, *data.xpos[body], *data.xquat[body], len(entries)),
            np.asarray(vertex_ids, dtype="<i4").tobytes(),
            np.asarray(weights, dtype="<f4").tobytes(),
        ))
    return b"".join(blocks)


def with_display_skin(xml):
    assert xml.count(FLEX_MARKER) == xml.count("  </deformable>") == 1
    return (xml.replace(FLEX_MARKER, FLEX_MARKER + DISPLAY_GROUP, 1)
            .replace("  </deformable>", DISPLAY_SKIN + "  </deformable>", 1))


def without_display_skin(xml):
    """Recover the teal flex scene when regenerating an existing display skin."""
    if DISPLAY_SKIN not in xml:
        return xml
    return xml.replace(DISPLAY_SKIN, "", 1).replace(FLEX_MARKER + DISPLAY_GROUP, FLEX_MARKER, 1)


def validate(original, candidate, points, faces):
    a, b = (mujoco.MjData(model) for model in (original, candidate))
    for model, data in ((original, a), (candidate, b)):
        mujoco.mj_resetDataKeyframe(model, data, model.key("neutral").id)
        mujoco.mj_forward(model, data)
    for attr in ("qpos0", "flex_elem", "flex_vert0", "actuator_ctrlrange", "body_mass", "jnt_type"):
        assert getattr(original, attr).tobytes() == getattr(candidate, attr).tobytes()
    assert candidate.nskin == 1 and candidate.skin_vertnum[0] == len(points)
    assert candidate.skin_facenum[0] == len(faces) and candidate.flex_group[0] == 5
    scene = mujoco.MjvScene(candidate, maxgeom=2048)
    cam = mujoco.MjvCamera()
    option = mujoco.MjvOption()
    mujoco.mjv_defaultFreeCamera(candidate, cam)
    assert not option.flexgroup[5] and option.skingroup[candidate.skin_group[0]]
    def skin_pose():
        mujoco.mjv_updateScene(candidate, b, option, None, cam, mujoco.mjtCatBit.mjCAT_ALL, scene)
        return scene.skinvert.reshape(-1, 3).copy()

    neutral = skin_pose()
    assert np.allclose(neutral, points, atol=8e-9, rtol=0)
    z = points[:, 2]
    radius = np.linalg.norm(points[:, :2], axis=1)
    cap_top = np.isclose(z, z.max(), rtol=0, atol=1e-10)
    cap_bottom = np.isclose(z, z.min(), rtol=0, atol=1e-10)
    assert np.max(radius) <= .036 + 1e-10
    unique, ids, inverse = np.unique(points, axis=0, return_index=True, return_inverse=True)
    assert np.sum(np.isclose(radius[ids][cap_top[ids]], .036, atol=1e-8, rtol=0)) == 144
    assert np.sum(np.isclose(radius[ids][cap_top[ids]], .02, atol=1e-8, rtol=0)) == 144
    edges = np.sort(np.concatenate((inverse[faces[:, [0, 1]]], inverse[faces[:, [1, 2]]],
                                    inverse[faces[:, [2, 0]]])), axis=1)
    assert np.all(np.unique(edges, axis=0, return_counts=True)[1] == 2)
    base_normals = np.cross(neutral[faces[:, 1]] - neutral[faces[:, 0]],
                            neutral[faces[:, 2]] - neutral[faces[:, 0]])
    assert np.all(np.linalg.norm(base_normals, axis=1) > 0)
    outcomes = []
    for command in (.002, -.002, 0.):
        a.ctrl[0] = b.ctrl[0] = command
        for _ in range(round(.4 / candidate.opt.timestep)):
            mujoco.mj_step(original, a)
            mujoco.mj_step(candidate, b)
            for field in ("qpos", "qvel", "qacc", "actuator_force", "flexvert_xpos"):
                assert getattr(a, field).tobytes() == getattr(b, field).tobytes()
        mujoco.mj_forward(original, a)
        mujoco.mj_forward(candidate, b)
        posed = skin_pose()
        diff = posed - neutral
        moving = b.xpos[candidate.body("reference_anchor").id] - [0, 0, z.max()]
        assert np.max(np.abs(diff[cap_bottom])) < 1e-8
        assert np.max(np.abs(diff[cap_top] - moving)) < 1e-8
        assert np.array_equal(posed, posed[ids[inverse]])
        assert np.isfinite(posed).all()
        deformed_normals = np.cross(posed[faces[:, 1]] - posed[faces[:, 0]],
                                    posed[faces[:, 2]] - posed[faces[:, 0]])
        assert np.all(np.sum(base_normals * deformed_normals, axis=1) > 0)
        outcomes.append({
            "command_mm": 1000 * command,
            "cap_displacement_mm": 1000 * float(moving[0]),
            "peak_skin_displacement_mm": 1000 * float(np.linalg.norm(diff, axis=1).max()),
        })
    assert not a.warning.number.any() and not b.warning.number.any()
    assert np.max(np.linalg.norm(diff, axis=1)) < .00005
    return {
        "mujoco_version": mujoco.__version__,
        "display_vertices": len(points),
        "welded_positions": len(unique),
        "display_triangles": len(faces),
        "binding_bodies": candidate.skin_bonenum.tolist()[0],
        "outer_and_inner_rim_segments": 144,
        "bitwise_matching_solver_steps": 3 * round(.4 / candidate.opt.timestep),
        "phases": outcomes,
        "neutral_and_driven_seams_coincident": True,
        "voxelization_or_remeshing_of_physics": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Existing asProSoRo model directory")
    parser.add_argument("--output", type=Path, default=Path("project"))
    parser.add_argument("--archive", type=Path, default=Path("asprosoro-origami-skin-studio.zip"))
    args = parser.parse_args()
    assert mujoco.__version__ == "4.0.1"
    source = args.source / SCENE
    workbench = (args.source / "workbench.xml").read_bytes()
    original_xml = without_display_skin(source.read_text(encoding="utf-8"))
    original = mujoco.MjModel.from_xml_string(original_xml, assets={"workbench.xml": workbench})
    data = mujoco.MjData(original)
    mujoco.mj_resetDataKeyframe(original, data, original.key("neutral").id)
    mujoco.mj_forward(original, data)
    base_height = float(data.flexvert_xpos[:, 2].min())
    points, faces = display_mesh(args.source / SOURCE_STL, base_height)
    influences, residual = bind_skin(original, data, points)
    binary = binary_skin(original, data, points, faces, influences)
    candidate_xml = with_display_skin(original_xml)
    baseline, modified = map(ET.fromstring, (original_xml, candidate_xml))
    deformable = modified.find("deformable")
    deformable.remove(deformable.find("skin"))
    assert deformable.find("flex").attrib.pop("group") == "5"
    assert ET.canonicalize(ET.tostring(baseline), strip_text=True) == ET.canonicalize(ET.tostring(modified), strip_text=True)
    assets = {"workbench.xml": workbench, SKIN: binary}
    model = mujoco.MjModel.from_xml_string(candidate_xml, assets=assets)
    evidence = validate(original, model, points, faces)
    evidence["max_source_surface_projection_mm"] = 1000 * float(residual.max())
    evidence["source_scene_sha256"] = sha256(original_xml.encode()).hexdigest()
    evidence["source_surface_sha256"] = sha256((args.source / SOURCE_STL).read_bytes()).hexdigest()

    args.output.mkdir(parents=True, exist_ok=True)
    package = {
        SCENE: candidate_xml.encode(),
        **assets,
        "validation.json": (json.dumps(evidence, indent=2) + "\n").encode(),
    }
    for name, contents in package.items():
        (args.output / name).write_bytes(contents)
    with ZipFile(args.archive, "w") as archive:
        for name, contents in sorted(package.items()):
            archive.writestr(ZipInfo(name), contents, ZIP_DEFLATED, compresslevel=9)
    with ZipFile(args.archive) as archive:
        assert archive.testzip() is None and all(archive.read(name) == value for name, value in package.items())
        rebuilt = mujoco.MjModel.from_xml_string(
            archive.read(SCENE).decode(), assets={name: archive.read(name) for name in assets})
        assert rebuilt.nskin == 1
        from_disk = mujoco.MjModel.from_xml_path(str(args.output / SCENE))
        assert from_disk.nskin == 1
    print(json.dumps(evidence, indent=2), flush=True)


if __name__ == "__main__":
    main()
