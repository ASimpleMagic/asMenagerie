"""Validate extraction and unloaded fixed-stand sweeps in native MuJoCo 4.0.1."""

import hashlib
import json

import mujoco
import numpy as np

from generate import FIXTURE_HEIGHT, HERE, PACKAGE, VARIANTS, generate_scene


MOTORS = ("motor_hip_FR", "motor_thigh_FR", "motor_calf_FR")
CLOSURE_PARTS = ("pivot", "axis")
TRIAL_SECONDS = 4
SWEEP_HZ = 0.5


def reset_home(model):
    data = mujoco.MjData(model)
    mujoco.mj_resetDataKeyframe(model, data, model.key("home").id)
    mujoco.mj_forward(model, data)
    return data


def closure_error(data):
    return max(
        np.linalg.norm(data.site(f"end_joint_FR_0_{part}").xpos -
                       data.site(f"end_joint_FR_1_{part}").xpos)
        for part in CLOSURE_PARTS
    )


def validate_extraction(variant, model):
    original = mujoco.MjModel.from_xml_path(str(PACKAGE / VARIANTS[variant]))
    full_home = reset_home(original)
    data = reset_home(model)
    assert (model.nq, model.nv, model.nu, model.neq) == (5, 5, 3, 2)
    assert model.nexclude == (1 if variant == "planar" else 0)
    assert data.ncon == 0
    assert tuple(model.actuator(i).name for i in range(model.nu)) == MOTORS
    np.testing.assert_array_equal(data.qpos, model.qpos0)
    np.testing.assert_array_equal(data.ctrl, np.zeros(3))
    np.testing.assert_array_equal(model.actuator_ctrlrange, np.tile([-0.35, 0.35], (model.nu, 1)))
    np.testing.assert_array_equal(model.actuator_forcerange, np.tile([-17.0, 17.0], (model.nu, 1)))
    source_equalities = [original.eq(model.eq(i).name).id for i in range(model.neq)]
    np.testing.assert_array_equal(model.eq_solref, original.eq_solref[source_equalities])
    np.testing.assert_array_equal(model.eq_solimp, original.eq_solimp[source_equalities])
    assert model.opt.timestep == original.opt.timestep
    assert model.opt.integrator == original.opt.integrator
    assert model.opt.cone == original.opt.cone

    fixture = model.body("leg_fixture").id
    shift = np.array([0, 0, FIXTURE_HEIGHT]) - full_home.body("MainBody").xpos
    for index in range(model.nbody):
        if index in (0, fixture):
            continue
        body = model.body(index)
        source = original.body(body.name)
        np.testing.assert_array_equal(body.mass, source.mass)
        np.testing.assert_array_equal(body.inertia, source.inertia)
        np.testing.assert_array_equal(body.ipos, source.ipos)
        np.testing.assert_allclose(data.xpos[index], full_home.xpos[source.id] + shift, atol=1e-12, rtol=0)
        np.testing.assert_allclose(data.xmat[index], full_home.xmat[source.id], atol=1e-12, rtol=0)

    for index in range(model.njnt):
        joint = model.joint(index)
        source = original.joint(joint.name)
        np.testing.assert_array_equal(joint.axis, source.axis)
        np.testing.assert_array_equal(joint.range, source.range)
        np.testing.assert_array_equal(joint.damping, source.damping)
        np.testing.assert_array_equal(joint.armature, source.armature)
    for index in range(model.nu):
        actuator = model.actuator(index)
        source = original.actuator(actuator.name)
        np.testing.assert_array_equal(actuator.gainprm, source.gainprm)
        np.testing.assert_array_equal(actuator.biasprm, source.biasprm)

    equality_rows = data.efc_type == mujoco.mjtConstraint.mjCNSTR_EQUALITY
    equality = data.efc_J.reshape(-1, model.nv)[equality_rows]
    rank = int(np.linalg.matrix_rank(equality, tol=1e-5))
    assert rank == 2
    assert closure_error(data) < 0.1e-6
    return {"home_anchor_gap_mm": closure_error(data) * 1000, "independent_dofs": model.nv - rank}


def sweep(model, amplitudes, phases):
    data = reset_home(model)
    steps = round(TRIAL_SECONDS / model.opt.timestep)
    positions = np.empty((steps, 3))
    fixture = data.body("leg_fixture").xpos.copy()
    digest = hashlib.sha256()
    peak_gap = 0.0
    contacts = 0
    for step in range(steps):
        phase = 2 * np.pi * SWEEP_HZ * step * model.opt.timestep
        data.ctrl[:] = amplitudes * np.sin(phase + phases)
        mujoco.mj_step(model, data)
        positions[step] = data.body("FootTip_FR").xpos
        peak_gap = max(peak_gap, closure_error(data))
        contacts += data.ncon
        for values in (data.qpos, data.qvel, data.ctrl):
            digest.update(values.astype("<f8", copy=False).tobytes())
    np.testing.assert_array_equal(data.body("leg_fixture").xpos, fixture)
    assert np.isfinite(positions).all() and not np.any(data.warning.number) and contacts == 0
    assert peak_gap < 0.001
    return {
        "peak_anchor_gap_mm": peak_gap * 1000,
        "tip_excursion_xyz_mm": (np.ptp(positions, axis=0) * 1000).tolist(),
        "contact_count": contacts,
        "repeatable_state_sha256": digest.hexdigest(),
    }


def main():
    assert mujoco.__version__ == "4.0.1"
    report = {"mujoco_version": mujoco.__version__, "seconds_per_trial": TRIAL_SECONDS,
              "sweep_hz": SWEEP_HZ, "repeats": 2, "variants": {}}
    for variant in VARIANTS:
        path = HERE / f"{variant}.xml"
        assert path.read_text(encoding="utf-8") == generate_scene(variant)
        model = mujoco.MjModel.from_xml_path(str(path))
        summary = validate_extraction(variant, model)
        summary["sweeps"] = {}
        cases = [
            *[(name, 0.08 * np.eye(3)[i], np.zeros(3)) for i, name in enumerate(MOTORS)],
            ("combined_phased", np.full(3, 0.35), np.array([0, np.pi / 3, np.pi / 2])),
        ]
        for name, amplitudes, phases in cases:
            result = sweep(model, amplitudes, phases)
            assert result == sweep(model, amplitudes, phases), (variant, name)
            if name in MOTORS:
                assert result["peak_anchor_gap_mm"] < 0.03
            summary["sweeps"][name] = {
                "amplitudes_rad": amplitudes.tolist(),
                "phases_rad": phases.tolist(),
                **result,
            }
        report["variants"][variant] = summary
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
