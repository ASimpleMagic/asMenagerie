"""Verify source pose, serial order and repeatable position commands in MuJoCo 4.0.1."""
import argparse
from hashlib import sha256
import json
from math import cos, pi
from pathlib import Path

import mujoco
import numpy as np

from generate import ATLAS, COMMANDS, HERE, MOUNT, REFERENCE, VARIANTS, configure_scene, source_forward


KEYFRAMES = ("home", "flexion_only", "matched_abduction", "matched_hips")
RAMP_SECONDS = 0.6
HOLD_SECONDS = 0.8


def reset(model, key="home"):
    data = mujoco.MjData(model)
    mujoco.mj_resetDataKeyframe(model, data, model.key(key).id)
    mujoco.mj_forward(model, data)
    return data


def verify_geometry(model, family, part_ids):
    original = mujoco.MjModel.from_xml_path(str(ATLAS / f"scene_{family.lower()}_c0.xml"))
    atlas = mujoco.MjData(original)
    mujoco.mj_forward(original, atlas)
    home = reset(model)
    translate = MOUNT - atlas.site("joint_marker_05").xpos
    for part in part_ids:
        name = f"part_{part:02}"
        np.testing.assert_allclose(home.geom(name).xpos, atlas.geom(name).xpos + translate, rtol=0, atol=1e-11)
        np.testing.assert_allclose(home.geom(name).xmat, atlas.geom(name).xmat, rtol=0, atol=1e-12)
        np.testing.assert_array_equal(model.geom(name).rgba, original.geom(name).rgba)
    for marker in ("joint_marker_05", "joint_marker_06", "joint_marker_07_fixed", "joint_marker_08"):
        np.testing.assert_allclose(home.site(marker).xpos, atlas.site(marker).xpos + translate, rtol=0, atol=1e-11)
    return home.site("foot_reference").xpos.copy()


def trial(model, key):
    data = reset(model)
    dt = model.opt.timestep
    target = model.key(key).ctrl.copy()
    steps = round((RAMP_SECONDS + HOLD_SECONDS) / dt)
    state = []
    for step in range(steps):
        phase = min((step + 1) * dt / RAMP_SECONDS, 1)
        data.ctrl[:] = (1 - cos(pi * phase)) / 2 * target
        mujoco.mj_step(model, data)
        assert data.ncon == 0 and not np.any(data.warning.number)
        state.append(np.concatenate((data.qpos, data.qvel)))
    mujoco.mj_forward(model, data)
    assert np.isfinite(state).all()
    actual = np.array([data.joint(name).qpos[0] for name in COMMANDS])
    np.testing.assert_allclose(actual, target, rtol=0, atol=1e-6)
    digest = sha256(np.asarray(state, dtype="<f8").tobytes()).hexdigest()
    return actual, data.site("foot_reference").xpos.copy(), digest


def verify_variant(variant, family, part_ids):
    scene = HERE / f"{variant}.xml"
    assert scene.read_text() == configure_scene(variant)
    model = mujoco.MjModel.from_xml_path(str(scene))
    assert (model.nq, model.nv, model.nu, model.nkey) == (3, 3, 3, len(KEYFRAMES))
    assert not np.any(model.geom_contype) and not np.any(model.geom_conaffinity)
    np.testing.assert_array_equal(model.opt.gravity, np.zeros(3))
    source_order = [entry["name"].removeprefix("rf_") for entry in REFERENCE[family]["joints"]]
    serial = [model.joint(index).name for index in range(model.njnt)]
    assert serial == [joint for joint in source_order if joint != "hip_rotation"]
    assert [model.actuator(index).name for index in range(model.nu)] == list(COMMANDS)
    assert all(model.joint(name).type == mujoco.mjtJoint.mjJNT_HINGE for name in COMMANDS)
    home_foot = verify_geometry(model, family, part_ids)
    anchors, axes, _ = source_forward(family)
    source_to_stand = MOUNT - anchors[0]
    cases = {}
    for key in KEYFRAMES:
        data = reset(model, key)
        offsets = dict(zip(COMMANDS, data.ctrl))
        _, _, expected = source_forward(family, offsets)
        exact = data.site("foot_reference").xpos.copy()
        np.testing.assert_allclose(exact, expected + source_to_stand, rtol=0, atol=1e-11)
        actual, foot, digest = trial(model, key)
        _, _, repeat = trial(model, key)
        assert digest == repeat
        np.testing.assert_allclose(foot, exact, rtol=0, atol=1e-6)
        cases[key] = {
            "command_rad": list(offsets.values()),
            "settled_rad": actual.tolist(),
            "foot_displacement_mount_xyz_mm": ((exact - home_foot) * 1000).tolist(),
            "repeatable_trajectory_sha256": digest,
        }
    return {
        "source_atlas_case": f"{family}-C0",
        "serial_order": source_order,
        "home_joint_axes_mount_xyz": np.round(axes, 12).tolist(),
        "home_foot_mount_xyz_m": home_foot.tolist(),
        "trials": cases,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    assert mujoco.__version__ == "4.0.1"
    report = {
        "mujoco_version": mujoco.__version__,
        "scope": "Kinematic comparison, synthetic inertias, no gravity or contacts",
        "mount_frame": "+X forward, +Y robot left, +Z up. Displacement is measured from each leg's own home.",
        "command_order": list(COMMANDS),
        "servo_trial": {"ramp_seconds": RAMP_SECONDS, "hold_seconds": HOLD_SECONDS, "repeats": 2},
        "variants": {variant: verify_variant(variant, *source) for variant, source in VARIANTS.items()},
    }
    result = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(result)
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
