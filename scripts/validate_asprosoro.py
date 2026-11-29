"""Validate the six asProSoRo Studio scenes with MuJoCo 4.0.1."""

import json
from xml.etree import ElementTree as ET

import mujoco
import numpy as np

from render_asprosoro import COMMAND_LIMIT, PLATE, ROOT, read_template


def require(condition, message):
    if not condition:
        raise ValueError(message)


def signed_volumes(vertices, tetrahedra):
    return np.linalg.det(vertices[tetrahedra[:, 1:]] - vertices[tetrahedra[:, :1]])


def element_set(tetrahedra):
    return sorted(map(tuple, np.sort(tetrahedra, axis=1)))


def sweep(model, data, points, tetrahedra, fixed, driven):
    steps = round(0.4 / model.opt.timestep)
    rest_volume = signed_volumes(points, tetrahedra)
    mujoco.mj_resetDataKeyframe(model, data, model.key("neutral").id)
    mujoco.mj_forward(model, data)
    require(np.allclose(data.flexvert_xpos, points, rtol=0, atol=1e-9), "Neutral mesh differs from source")

    stage = model.joint("lateral_displacement").qposadr[0]
    min_volume_ratio = 1.0
    endpoints = []
    for target in (COMMAND_LIMIT, -COMMAND_LIMIT, 0.0):
        data.ctrl[0] = target
        for _ in range(steps):
            mujoco.mj_step(model, data)
            volume_ratio = signed_volumes(data.flexvert_xpos, tetrahedra) / rest_volume
            min_volume_ratio = min(min_volume_ratio, float(volume_ratio.min()))
            require(np.isfinite(data.qpos).all() and np.isfinite(data.qvel).all(), "Non-finite simulation state")
            require((volume_ratio > 0).all(), "Collapsed or inverted tetrahedron")
        mujoco.mj_forward(model, data)
        vertices = data.flexvert_xpos.copy()
        require(np.allclose(vertices[fixed], points[fixed], rtol=0, atol=1e-9), "Fixed mount moved")
        displacement = np.array([data.qpos[stage], 0, 0])
        require(np.allclose(vertices[driven] - points[driven], displacement, rtol=0, atol=1e-9),
                "Driven nodes did not follow the reference anchor")
        require(abs(displacement[0] - target) < 0.00008, "Anchor missed the command by more than 0.08 mm")
        endpoints.append(vertices)

    require(abs(data.time - 3 * steps * model.opt.timestep) < 1e-8, "Simulation time did not advance as expected")
    require(not data.warning.number.any(), f"MuJoCo warnings: {data.warning.number.tolist()}")
    require(np.max(np.linalg.norm(endpoints[-1] - points, axis=1)) < 0.00005, "Mesh did not settle back to neutral")
    return np.asarray(endpoints), min_volume_ratio


def validate(key, info):
    points, tets, fixed, driven, _, young, poisson = read_template(ROOT / "source" / f"{key}.inp", info)
    scene = ROOT / f"scene_{key.replace('-', '_')}.xml"
    model = mujoco.MjModel.from_xml_path(str(scene))
    require(model.nflex == 1 and model.flex_vertnum[0] == len(points), "Unexpected flex vertex count")
    require(element_set(model.flex_elem.reshape(-1, 4)) == element_set(tets), "Tetrahedron connectivity changed")
    material = ET.parse(scene).find("./deformable/flex/elasticity")
    require(float(material.attrib["young"]) == young and float(material.attrib["poisson"]) == poisson,
            "Material changed")

    rest = points + [0, 0, PLATE]
    fixed = sorted(fixed)
    driven = sorted(driven)
    data = mujoco.MjData(model)
    endpoints, minimum = sweep(model, data, rest, tets, fixed, driven)
    repeated, _ = sweep(model, data, rest, tets, fixed, driven)
    require(np.array_equal(endpoints, repeated), "Reset did not reproduce the same endpoint meshes")
    print(f"{info['name']}: {len(points)} vertices, {len(tets)} tets, "
          f"endpoints {1e3 * (endpoints[:2, driven[0], 0] - rest[driven[0], 0])} mm, "
          f"minimum volume ratio {minimum:.3f}, zero warnings, repeatable", flush=True)


def main():
    require(mujoco.__version__ == "4.0.1", "Install MuJoCo 4.0.1 for the validated solver behavior")
    sources = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    for key, info in sources.items():
        validate(key, info)


if __name__ == "__main__":
    main()
