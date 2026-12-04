"""Check the fixed-stand sample against asRoBallet and exercise every servo."""

import json
from pathlib import Path

import mujoco
import numpy as np


def validate():
    scene_dir = Path(__file__).resolve().parent
    asroballet = scene_dir.parent
    version = mujoco.mj_versionString()
    if version != "4.0.1":
        raise RuntimeError(f"Expected MuJoCo 4.0.1, got {version}")

    model = mujoco.MjModel.from_xml_path(str(scene_dir / "scene.xml"))
    original = mujoco.MjModel.from_xml_path(str(asroballet / "scene.xml"))
    original_pose = original.key("upright")
    home = model.key("home")
    data = mujoco.MjData(model)
    assert (model.nq, model.nv, model.nu, model.nmesh) == (10, 10, 10, 12)

    # The torso subtree is a byte-for-byte excerpt of the original model.
    full_model = (asroballet / "common/base_contents.xml").read_text()
    torso_start = full_model.index('  <body name="torso_link"')
    wheels_start = full_model.index('  <body name="wheel_1_axle_link"', torso_start)
    full_torso = full_model[torso_start:wheels_start]
    assert (scene_dir / "torso.xml").read_text() == f"<mujocoinclude>\n{full_torso}</mujocoinclude>\n"

    names = [model.actuator(i).name for i in range(model.nu)]
    for index, name in enumerate(names):
        joint = model.joint(name).id
        reference_joint = original.joint(name).id
        reference_actuator = original.actuator(name).id
        assert model.jnt_type[joint] == mujoco.mjtJoint.mjJNT_HINGE
        np.testing.assert_array_equal(model.jnt_range[joint], original.jnt_range[reference_joint])
        np.testing.assert_array_equal(model.actuator_ctrlrange[index], original.actuator_ctrlrange[reference_actuator])
        np.testing.assert_array_equal(model.actuator_forcerange[index], original.actuator_forcerange[reference_actuator])
        qpos = model.jnt_qposadr[joint]
        reference_qpos = original.jnt_qposadr[reference_joint]
        assert home.qpos[qpos] == original_pose.qpos[reference_qpos]
        assert home.ctrl[index] == original_pose.ctrl[reference_actuator]

    stand = model.body("upper_body_stand").id
    torso = model.body("torso_link").id
    fixtures = [model.geom(name).id for name in ("stand_foot", "stand_column", "stand_mount", "floor")]
    moving_proxies = [
        index for index in range(model.ngeom)
        if model.geom_contype[index] and model.body_weldid[model.geom_bodyid[index]] != 0
    ]
    assert model.body_weldid[stand] == model.body_weldid[torso] == 0

    largest_error = 0.0
    smallest_motion = float("inf")
    minimum_fixture_separation = float("inf")
    largest_mount_translation = 0.0
    offsets = (-0.3, 0.3)
    ramp_seconds = 0.4
    trial_seconds = 3.0
    steps = round(trial_seconds / model.opt.timestep)
    for key in ("neutral", "home"):
        for index, name in enumerate(names):
            joint_position = model.jnt_qposadr[model.joint(name).id]
            for offset in offsets:
                mujoco.mj_resetDataKeyframe(model, data, model.key(key).id)
                mujoco.mj_forward(model, data)
                start_controls = data.ctrl.copy()
                start_mount = data.xpos[torso].copy()
                start_joint = float(data.qpos[joint_position])
                target = start_controls[index] + offset
                assert model.actuator_ctrlrange[index, 0] <= target <= model.actuator_ctrlrange[index, 1]
                for step in range(steps):
                    data.ctrl[index] = start_controls[index] + offset * min(data.time / ramp_seconds, 1.0)
                    mujoco.mj_step(model, data)
                    assert data.ncon == 0, (key, name, offset, step)
                    if step % 25 == 0:
                        distance = min(
                            mujoco.mj_geomDistance(model, data, fixture, moving, 1.0, None)
                            for fixture in fixtures for moving in moving_proxies
                        )
                        minimum_fixture_separation = min(minimum_fixture_separation, distance)
                        largest_mount_translation = max(
                            largest_mount_translation, float(np.linalg.norm(data.xpos[torso] - start_mount))
                        )
                assert not any(warning.number for warning in data.warning), (key, name, offset)
                error = abs(float(data.qpos[joint_position]) - target)
                motion = abs(float(data.qpos[joint_position]) - start_joint)
                largest_error = max(largest_error, error)
                smallest_motion = min(smallest_motion, motion)

    assert smallest_motion > 0.27 and largest_error < 0.025
    assert minimum_fixture_separation > 0 and largest_mount_translation < 1e-12
    return {
        "mujoco": version,
        "position_actuators": names,
        "keyframes": ["neutral", "home"],
        "controlled_sweeps": len(names) * len(offsets) * 2,
        "target_offsets_rad": offsets,
        "trial_seconds": trial_seconds,
        "maximum_settled_error_rad": round(largest_error, 8),
        "minimum_travel_rad": round(smallest_motion, 8),
        "maximum_mount_translation_m": round(largest_mount_translation, 10),
        "minimum_sampled_fixture_separation_m": round(minimum_fixture_separation, 8),
        "contacts_during_trials": 0,
    }


if __name__ == "__main__":
    print(json.dumps(validate(), indent=2))
