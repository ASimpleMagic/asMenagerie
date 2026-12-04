"""Build matched front-right C0 legs from the source atlas and RF URDF frames."""
import argparse
from copy import deepcopy
import json
from math import cos, sin
from pathlib import Path
from xml.etree import ElementTree as ET

import numpy as np


HERE = Path(__file__).resolve().parent
ATLAS = HERE.parent
REFERENCE = json.loads((HERE / "reference.json").read_text())["variants"]
VARIANTS = {
    "side-mounted": ("S", (2, 6, 10, 14)),
    "front-mounted": ("F", (7, 8, 9, 12)),
}
MOUNT = np.array([0.0, 0.0, 0.58])
COMMANDS = ("hip_flexion", "hip_abduction", "knee_flexion")
COMMAND_LIMIT = 0.35
MOTION_TEST = 0.25


def fmt(values):
    return " ".join(format(0 if abs(v) < 1e-14 else v, ".13g") for v in values)


def rotation(axis, angle):
    unit = np.asarray(axis) / np.linalg.norm(axis)
    skew = np.cross(unit, np.eye(3)).T
    return np.eye(3) + sin(angle) * skew + (1 - cos(angle)) * (skew @ skew)


def source_forward(family, offsets=None):
    reference = REFERENCE[family]
    home = reference["home"]
    angles = [*home["q_rad"][:2], home["theta_rad"], home["q_rad"][2]]
    p, r = np.zeros(3), np.eye(3)
    anchors, axes = [], []
    for frame, home_angle in zip(reference["joints"], angles):
        p = p + r @ frame["xyz"]
        roll, pitch, yaw = frame["rpy"]
        r = r @ rotation([0, 0, 1], yaw) @ rotation([0, 1, 0], pitch) @ rotation([1, 0, 0], roll)
        axis = np.asarray(frame["axis"])
        anchor = p.copy()
        anchors.append(anchor)
        axes.append(r @ (axis / np.linalg.norm(axis)))
        offset = (offsets or {}).get(frame["name"].removeprefix("rf_"), 0.0)
        r = r @ rotation(axis, home_angle + offset)
    return np.array(anchors), np.array(axes), p + r @ reference["foot_point_local_m"]


def configure_scene(variant):
    family, part_ids = VARIANTS[variant]
    atlas = ET.parse(ATLAS / f"scene_{family.lower()}_c0.xml").getroot()
    stance = atlas.find("worldbody/body")
    leg_geoms = [deepcopy(stance.find(f"geom[@name='part_{i:02}']")) for i in part_ids]
    marker_names = ("joint_marker_05", "joint_marker_06", "joint_marker_07_fixed", "joint_marker_08")
    markers = [deepcopy(stance.find(f"site[@name='{name}']")) for name in marker_names]
    atlas_anchors = np.array([np.fromstring(marker.get("pos"), sep=" ") for marker in markers])
    anchors, axes, foot = source_forward(family)
    source_to_atlas = atlas_anchors[0] - anchors[0]
    np.testing.assert_allclose(anchors + source_to_atlas, atlas_anchors, rtol=0, atol=1e-11)
    assert REFERENCE[family]["home"]["theta_rad"] == 0
    atlas_to_stand = MOUNT - atlas_anchors[0]
    scene = ET.Element("mujoco", model=f"ASimpleDog · {variant.title()} {family}-C0 front-right leg")
    scene.append(ET.Comment(" Source atlas geometry and RF URDF joint axes. Kinematic inspection stand with uncalibrated inertias. "))
    ET.SubElement(scene, "compiler", angle="radian", meshdir="../meshes")
    ET.SubElement(scene, "include", file="../common/workbench.xml")
    ET.SubElement(scene, "include", file="fixture.xml")
    ET.SubElement(scene, "option", timestep="0.0025", gravity="0 0 0", integrator="implicitfast")
    ET.SubElement(scene, "statistic", center="-0.045 0.02 0.34", extent="0.85")
    asset = ET.SubElement(scene, "asset")
    for geom in leg_geoms:
        mesh = deepcopy(atlas.find(f"asset/mesh[@name='{geom.get('mesh')}']"))
        mesh.set("file", Path(mesh.get("file")).name)
        asset.append(mesh)
    world = ET.SubElement(scene, "worldbody")
    parent = world
    previous = np.zeros(3)
    tree_order = []
    for i, (frame, anchor, axis, marker, geom) in enumerate(
        zip(REFERENCE[family]["joints"], atlas_anchors, axes, markers, leg_geoms)
    ):
        joint = frame["name"].removeprefix("rf_")
        body_pos = anchor + atlas_to_stand
        parent = ET.SubElement(parent, "body", name=frame["child"], pos=fmt(body_pos - previous))
        if joint != "hip_rotation":
            ET.SubElement(parent, "inertial", pos="0 0 0", mass="0.2", diaginertia="0.003 0.003 0.003")
            ET.SubElement(parent, "joint", name=joint, type="hinge", axis=fmt(axis),
                          range=f"-{COMMAND_LIMIT} {COMMAND_LIMIT}", damping="0.15", armature="0.002")
            tree_order.append(joint)
        else:
            parent.append(ET.Comment(" Welded at the zero-twist C0 reference. "))
        geom.set("pos", fmt(np.fromstring(geom.get("pos"), sep=" ") - anchor))
        geom.set("density", "0")
        parent.append(geom)
        marker.set("pos", "0 0 0")
        marker.set("size", "0.006")
        parent.append(marker)
        previous = body_pos
    ET.SubElement(parent, "site", name="foot_reference", type="sphere",
                  pos=fmt(foot + source_to_atlas - atlas_anchors[-1]), size="0.006",
                  rgba="0.95 0.75 0.24 1", group="3")
    for name, offset in (("oblique", [0.75, -1.15, 0.48]), ("front", [1.3, 0, 0.15]), ("side", [0, -1.3, 0.15])):
        backwards = np.asarray(offset) / np.linalg.norm(offset)
        right = np.cross([0, 0, 1], backwards)
        right /= np.linalg.norm(right)
        camera_center = np.array([-0.045, 0.02, 0.34])
        ET.SubElement(world, "camera", name=name, pos=fmt(camera_center + offset),
                      xyaxes=fmt([*right, *np.cross(backwards, right)]), fovy="39")
    actuators = ET.SubElement(scene, "actuator")
    for control in COMMANDS:
        ET.SubElement(actuators, "position", name=control, joint=control, kp="95", dampratio="1",
                      ctrlrange=f"-{COMMAND_LIMIT} {COMMAND_LIMIT}")
    keyframes = ET.SubElement(scene, "keyframe")
    for name, controls in (
        ("home", {}),
        ("flexion_only", {"hip_flexion": MOTION_TEST}),
        ("matched_abduction", {"hip_abduction": 0.20}),
        ("matched_hips", {"hip_flexion": MOTION_TEST, "hip_abduction": MOTION_TEST}),
    ):
        ET.SubElement(keyframes, "key", name=name,
                      qpos=fmt([controls.get(joint, 0) for joint in tree_order]),
                      ctrl=fmt([controls.get(control, 0) for control in COMMANDS]))
    ET.indent(scene, space="  ")
    return ET.tostring(scene, encoding="unicode") + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for variant in VARIANTS:
        path = HERE / f"{variant}.xml"
        content = configure_scene(variant)
        if args.check:
            assert path.read_text() == content, variant
        else:
            path.write_text(content)


if __name__ == "__main__":
    main()
