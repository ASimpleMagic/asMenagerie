# asProSoRo

Displacement-controlled MuJoCo 4.0.1 scenes for the soft robotic modules in the [ProSoRo Family](https://prosoro.tech/). Each scene fixes the source mounting nodes and moves the driven node set in x using the `lateral_displacement` actuator. In Studio, use **Run** and **Inspector → Controls** to move the anchor by up to 2 mm in either direction. The `neutral` keyframe restores the undeformed state. [Family guide](https://docs.asimplemagic.com/asmenagerie/asprosoro/)

| Configuration | MJCF entry | Nodes | Tetrahedra |
| --- | --- | ---: | ---: |
| Cylinder | [`scene_cylinder.xml`](scene_cylinder.xml) | 2,483 | 12,135 |
| MetaFinger | [`scene_metafinger.xml`](scene_metafinger.xml) | 854 | 2,221 |
| MetaFinger Surf | [`scene_metafinger_surf.xml`](scene_metafinger_surf.xml) | 900 | 2,663 |
| MetaBall | [`scene_metaball.xml`](scene_metaball.xml) | 1,360 | 4,019 |
| MetaBall coarsened mesh | [`scene_metaball_coarsened.xml`](scene_metaball_coarsened.xml) | 1,149 | 3,124 |
| OmniNeck | [`scene_omnineck.xml`](scene_omnineck.xml) | 1,371 | 4,192 |

## Validation

The conversion preserves the original C3D4 mesh, the source linear elastic constants, the two mounting node sets, and the reference point. It converts millimetres to metres and MPa to Pa. The demonstration fixes the base, gives the reference point a single slide axis, and uses a nominal density of 1,100 kg/m³ for lumped masses. Gravity and contact are disabled for this exercise. The mount representation, mass, damping and position servo are specific to the Studio scenes. The scope is repeatable lateral deformation, with the original camera and estimation experiments documented separately. [Research and hardware](https://docs.asimplemagic.com/asmenagerie/asprosoro/research-and-hardware)

The native validation uses two runs from `neutral`, holding each of +2 mm, −2 mm and zero for 0.4 simulated seconds. It checks the source geometry and connectivity, fixed boundary, driven boundary, actuator tracking, tetrahedral volumes throughout the motion, zero warnings, and repeatability after reset. Regenerate the scenes and the Studio ZIP, then run the check from the repository root with NumPy and `mujoco==4.0.1` installed.

```sh
python3 scripts/render_asprosoro.py
python3 scripts/validate_asprosoro.py
```

## Sources and citation

The original templates and their MIT notices are under [`source/`](source/). [`sources.json`](sources.json) identifies the pinned project revisions, mesh paths, checksums, and boundary sets. Cite the [original ProSoRo paper](https://doi.org/10.1002/aisy.202500444) and the applicable [follow-on project](https://prosoro.tech/). The [published source collection](https://github.com/ASimpleMagic/asMenagerie/releases/tag/asprosoro-sources-2026-11-28) includes the research media, hardware references, and estimator assets.
