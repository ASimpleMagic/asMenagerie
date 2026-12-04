# SPDX-FileCopyrightText: Copyright (c) 2026 The Newton Developers
# SPDX-License-Identifier: Apache-2.0
"""Check the BallBot rigid equivalent and exercise the published Newton policies in MuJoCo 4.0.1.

The policy adapter follows Newton v1.6.0 and the Studio asroballet adapter.
Requires mujoco==4.0.1, numpy and onnxruntime. No network access is needed.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path
import zipfile

import mujoco
import numpy as np
import onnxruntime as ort

from generate import FULL, HERE, effective_inertia, upright, upper_body_inertia


WHEELS = tuple(f"wheel_{index}_axle_joint" for index in range(1, 4))
POLICIES = {
    "station_keeping": (17, "e4e0d25c5d61219975c7de128e010ff32a550659a9b3a61d784c5f49f79a4a96"),
    "velocity_tracking": (16, "3cad73632c4d142ddc7b30fcc13714f0b9d6cf0c0a4638c2865e354b920d8ed1"),
}
TRIALS = (
    ("uncontrolled", 3, None, (0.0, 0.0, 0.0)),
    ("station", 20, "station_keeping", (0.0, 0.0, 0.0)),
    ("forward", 10, "velocity_tracking", (0.30, 0.0, 0.0)),
    ("lateral", 10, "velocity_tracking", (0.0, -0.25, 0.0)),
    ("turn", 10, "velocity_tracking", (0.0, 0.0, 0.50)),
    ("combined", 10, "velocity_tracking", (0.30, -0.20, 0.35)),
)
HZ = 100
SUBSTEPS = 5


def check_equivalence(model):
    original = mujoco.MjModel.from_xml_path(str(FULL / "scene.xml"))
    full = upright(original)
    reduced = upright(model)
    np.testing.assert_allclose(reduced.qpos, model.qpos0, rtol=0, atol=1e-15)
    np.testing.assert_array_equal(reduced.ctrl, np.zeros(3))
    assert model.nu == 3 and model.nkey == 1
    np.testing.assert_allclose(model.opt.timestep * SUBSTEPS, 1 / HZ, rtol=0, atol=1e-15)
    for name in ("floating_base_joint", "ball_free_joint"):
        assert model.jnt_type[model.joint(name).id] == mujoco.mjtJoint.mjJNT_FREE
    assert model.body_parentid[model.body("ball_link").id] == 0
    assert model.actuator("wheel_1_axle_joint").id == 0
    assert model.actuator("wheel_2_axle_joint").id == 1
    assert model.actuator("wheel_3_axle_joint").id == 2
    for index in range(model.njnt):
        joint = model.joint(index)
        full_joint = original.joint(joint.name)
        width = 7 if joint.type[0] == mujoco.mjtJoint.mjJNT_FREE else 1
        new_adr, full_adr = int(joint.qposadr[0]), int(full_joint.qposadr[0])
        np.testing.assert_allclose(reduced.qpos[new_adr:new_adr+width], full.qpos[full_adr:full_adr+width],
                                   rtol=0, atol=1e-14)
    ballast_id = model.body("ballast").id
    assert model.body_jntnum[ballast_id] == 0
    expected = upper_body_inertia(original, full)
    actual = effective_inertia(model, reduced, ballast_id, [ballast_id])
    for lhs, rhs in zip(expected, actual):
        # MuJoCo diagonalizes fullinertia on compilation.
        np.testing.assert_allclose(lhs, rhs, rtol=0, atol=1e-8)
    np.testing.assert_allclose(model.body_mass.sum(), original.body_mass.sum(), rtol=0, atol=1e-12)
    np.testing.assert_allclose(reduced.subtree_com[0], full.subtree_com[0], rtol=0, atol=1e-12)
    return {
        "ballast_mass_kg": expected[0],
        "ballast_com_in_mount_frame_m": expected[1].tolist(),
        "ballast_inertia_about_com_in_mount_frame_kg_m2": expected[2].tolist(),
        "system_mass_with_ball_kg": float(model.body_mass.sum()),
        "system_com_at_reset_m": reduced.subtree_com[0].tolist(),
        "dimensions": {key: getattr(model, key) for key in ("nq", "nv", "nu", "nbody", "nsensor")},
    }


def load_policies():
    options = ort.SessionOptions()
    options.intra_op_num_threads = options.inter_op_num_threads = 1
    options.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
    sessions = {}
    with zipfile.ZipFile(FULL.parent / "assets/asroballet-studio.zip") as archive:
        for name, (width, expected_hash) in POLICIES.items():
            policy = archive.read(f"policies/{name}.onnx")
            assert hashlib.sha256(policy).hexdigest() == expected_hash
            session = ort.InferenceSession(policy, options, providers=["CPUExecutionProvider"])
            (sensor,), (motor,) = session.get_inputs(), session.get_outputs()
            assert sensor.shape[-1] == width and motor.shape[-1] == 3
            sessions[name] = session, sensor.name, motor.name
    return sessions


def run_trial(model, seconds, policy, target, sessions):
    data = upright(model)
    base = model.body("base_link").id
    ball = model.body("ball_link").id
    floor_geom = model.geom("floor").id
    ball_geom = model.geom("ball_link_geom").id
    slam = data.site("slam_site").xpos
    ball_vel = data.sensor("ball_vel").data
    gyro = data.sensor("imu_gyro").data
    wheel = [model.actuator(name).id for name in WHEELS]
    rotation = data.xmat[base].reshape(3, 3)
    xy0 = slam[:2].copy()
    yaw0 = math.atan2(rotation[1, 0], rotation[0, 0])
    sin0, cos0 = math.sin(yaw0), math.cos(yaw0)
    world_to_ref = np.array(((cos0, sin0), (-sin0, cos0)))
    action = np.zeros(3, dtype=np.float32)
    trace = []
    fingerprint = hashlib.sha256()
    ticks = seconds * HZ
    for tick in range(ticks + 1):
        mujoco.mj_step1(model, data)
        assert np.isfinite(data.qpos).all() and np.isfinite(data.qvel).all()
        roll = math.atan2(rotation[2, 1], rotation[2, 2])
        pitch = math.asin(np.clip(-rotation[2, 0], -1, 1))
        yaw_error = math.atan2(rotation[1, 0], rotation[0, 0]) - yaw0
        sin_error, cos_error = math.sin(yaw_error), math.cos(yaw_error)
        dx, dy = world_to_ref @ (slam[:2] - xy0)
        if policy and tick < ticks:
            com = 10 * (rotation.T @ (data.subtree_com[0] - data.xipos[ball]))
            if policy == "station_keeping":
                features = (*ball_vel[:2], dx, dy, roll, pitch, sin_error, cos_error)
            else:
                features = (*ball_vel[:2], *target, roll, pitch)
            session, input_name, output_name = sessions[policy]
            observation = np.array([[*features, *com, *gyro, *action]], dtype=np.float32)
            (result,) = session.run([output_name], {input_name: observation})
            assert result.shape == (1, 3) and np.isfinite(result).all()
            action = np.clip(result[0], -1, 1)
            data.ctrl[wheel] = action
        contacts = data.contact.geom[data.contact.efc_address >= 0]
        floor_contacts = contacts[np.any(contacts == floor_geom, axis=1)]
        trace.append((data.time, *ball_vel[:2], gyro[2], math.degrees(roll), math.degrees(pitch),
                      math.degrees(math.atan2(sin_error, cos_error)), dx, dy,
                      np.any(floor_contacts == ball_geom), np.any(np.all(floor_contacts != ball_geom, axis=1))))
        for values in (data.qpos, data.qvel, data.ctrl):
            fingerprint.update(values.astype("<f8", copy=False).tobytes())
        if tick < ticks:
            mujoco.mj_step2(model, data)
            mujoco.mj_step(model, data, nstep=SUBSTEPS - 1)
    warnings = {i: int(c) for i, c in enumerate(data.warning.number) if c}
    return np.asarray(trace), fingerprint.hexdigest(), warnings


def report(name, seconds, policy, target, run):
    trace, digest, warnings = run
    steady = trace[2*HZ:]
    tilt = np.max(np.abs(trace[:, 4:6]), axis=1)
    limit_crossings = np.flatnonzero(tilt > 20)
    max_tilt = float(tilt.max())
    ball_contact = float(steady[:, 9].mean())
    others_touching = int(trace[:, 10].sum())
    row = {
        "name": name, "seconds": seconds, "policy": policy, "target_vx_vy_wz": target,
        "max_abs_roll_deg": float(np.abs(trace[:, 4]).max()),
        "max_abs_pitch_deg": float(np.abs(trace[:, 5]).max()),
        "first_above_20_deg_s": float(trace[limit_crossings[0], 0]) if len(limit_crossings) else None,
        "settled_ball_floor_contact_fraction": ball_contact,
        "other_floor_contact_samples": others_touching,
        "warnings": warnings, "repeated_trajectory_sha256": digest,
    }
    assert abs(trace[-1, 0] - seconds) < 1e-8 and not warnings, row
    if not policy:
        assert max_tilt > 20, row
        return row
    assert max_tilt < 20 and ball_contact >= 0.99 and not others_touching, row
    if policy == "station_keeping":
        drift = float(np.linalg.norm(trace[:, 7:9], axis=1).max())
        heading = float(np.abs(trace[:, 6]).max())
        speed = float(np.linalg.norm(steady[:, 1:3], axis=1).mean())
        assert drift <= 0.15 and heading <= 10 and speed <= 0.07, row
        row.update(max_station_drift_m=drift, max_heading_error_deg=heading, settled_mean_speed_m_s=speed)
    else:
        mean = steady[:, 1:4].mean(axis=0)
        mae = np.abs(steady[:, 1:4] - target).mean(axis=0)
        assert np.all(mae <= [0.1, 0.1, 0.15]), row
        active = np.flatnonzero(target)
        assert np.all(mae[active] <= 0.5 * np.abs(np.asarray(target)[active])), row
        row.update(settled_mean_vx_vy_wz=mean.tolist(), settled_mae_vx_vy_wz=mae.tolist())
    return row


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene", type=Path, default=HERE / "scene.xml")
    args = parser.parse_args()
    if mujoco.__version__ != "4.0.1":
        raise SystemExit("Validate with the pinned MuJoCo 4.0.1 runtime.")
    standalone = mujoco.MjModel.from_xml_path(str(args.scene.resolve()))
    inertia = check_equivalence(standalone)
    policies = load_policies()
    reports = []
    for name, seconds, policy, target in TRIALS:
        first = run_trial(standalone, seconds, policy, target, policies)
        second = run_trial(standalone, seconds, policy, target, policies)
        assert first[1] == second[1] and first[2] == second[2], name
        reports.append(report(name, seconds, policy, target, first))
    print(json.dumps({
        "mujoco": mujoco.__version__, "onnxruntime": ort.__version__, "policy_hz": HZ,
        "policy_sha256": {name: digest for name, (_, digest) in POLICIES.items()},
        "inertial_equivalence": inertia, "trial_repeats": 2, "trials": reports,
    }, indent=2))
