# asProSoRo

Displacement-controlled MuJoCo 4.0.1 scenes for soft robotic modules. Each scene fixes the lower mounting region and moves the upper mounting region in x using the `lateral_displacement` actuator. In Studio, use **Run** and **Inspector → Controls** to move the anchor by up to 2 mm in either direction. The `neutral` keyframe restores the undeformed state. [ProSoRo Family](https://prosoro.tech/) · [Studio guide](https://docs.asimplemagic.com/asmenagerie/asprosoro/)

Each scene displays a teal surface bound to the original simulation bodies. The accompanying `.skn` file supplies the display geometry while the tetrahedral mesh drives deformation.

## Converted Abaqus templates

| Configuration | MJCF entry | Nodes | Tetrahedra |
| --- | --- | ---: | ---: |
| Cylinder | [`scene_cylinder.xml`](scene_cylinder.xml) | 2,483 | 12,135 |
| MetaFinger | [`scene_metafinger.xml`](scene_metafinger.xml) | 854 | 2,221 |
| MetaFinger Surf | [`scene_metafinger_surf.xml`](scene_metafinger_surf.xml) | 900 | 2,663 |
| MetaBall | [`scene_metaball.xml`](scene_metaball.xml) | 1,360 | 4,019 |
| MetaBall coarsened mesh | [`scene_metaball_coarsened.xml`](scene_metaball_coarsened.xml) | 1,149 | 3,124 |
| OmniNeck | [`scene_omnineck.xml`](scene_omnineck.xml) | 1,371 | 4,192 |

### Validation

The conversion preserves the original C3D4 mesh, the source linear elastic constants, the two mounting node sets, and the reference point. It converts millimetres to metres and MPa to Pa. The demonstration fixes the base, gives the reference point a single slide axis, and uses a nominal density of 1,100 kg/m³ for lumped masses. Gravity and contact are disabled for this exercise. The mount representation, mass, damping and position servo are specific to the Studio scenes. The scope is repeatable lateral deformation, with the original camera and estimation experiments documented separately. [Research and hardware](https://docs.asimplemagic.com/asmenagerie/asprosoro/research-and-hardware)

The native validation uses two runs from `neutral`, holding each of +2 mm, −2 mm and zero for 0.4 simulated seconds. It checks the source geometry and connectivity, fixed boundary, driven boundary, actuator tracking, tetrahedral volumes throughout the motion, zero warnings, and repeatability after reset. Regenerate the scenes and the Studio ZIP, then run the check from the repository root with NumPy and `mujoco==4.0.1` installed.

```sh
python3 scripts/render_asprosoro.py
python3 scripts/validate_asprosoro.py
```

## Original-study designs

Four scenes use geometric reconstructions sized from the prototype photographs, study figures and reference hardware. **Original Omni-neck** uses a remesh of the archived soft body STL. Its volume differs from the source surface by 0.25%. The OmniNeck scene above uses the follow-on project's released Abaqus template. [Study and Supporting Information](https://doi.org/10.1002/aisy.202500444) · [Prototype photographs](https://prosoro.github.io/) · [Original hardware archive](https://github.com/ASimpleMagic/asMenagerie/releases/tag/asprosoro-sources-2026-11-28)

| Configuration | MJCF entry | Nodes | Tetrahedra |
| --- | --- | ---: | ---: |
| Octagonal prism reconstruction | [`scene_octagonal_prism.xml`](scene_octagonal_prism.xml) | 858 | 3,371 |
| Quadrangular prism reconstruction | [`scene_quadrangular_prism.xml`](scene_quadrangular_prism.xml) | 675 | 2,501 |
| Origami reconstruction | [`scene_origami.xml`](scene_origami.xml) | 2,245 | 8,041 |
| Dome reconstruction | [`scene_dome.xml`](scene_dome.xml) | 1,030 | 2,757 |
| Original Omni-neck | [`scene_omnineck_original_hardware.xml`](scene_omnineck_original_hardware.xml) | 2,005 | 6,856 |

The five scenes use simplified mounts, linear elasticity matched to the study's initial shear modulus, and an assumed Poisson ratio of 0.475. They demonstrate lateral deformation with gravity and contact disabled. All five passed two +2, −2 and 0 mm command cycles from neutral in MuJoCo 4.0.1. The tests produced repeatable displacement and reset results, zero warnings, and a minimum tetrahedral volume overall of 97.2% of rest volume. Agreement with the experimental force data and compatibility with the trained estimators remain unverified. [Reconstruction validation](source/original-study/reconstructions-validation.json) · [Original Omni-neck validation](source/original-study/omnineck-validation.json)

The source folder retains the four authored surfaces, their geometry generators, and the archived Omni-neck soft body STL. The provenance records identify the figure references, dimensions, assumptions, and checksums. [Surface sources](source/original-study/) · [Reconstruction provenance](source/original-study/reconstructions-provenance.json) · [Original Omni-neck provenance](source/original-study/omnineck-provenance.json)

## Sources and citation

The original templates and their MIT notices are under [`source/`](source/). [`sources.json`](sources.json) identifies the pinned project revisions, mesh paths, checksums, and boundary sets. Cite the [original ProSoRo paper](https://doi.org/10.1002/aisy.202500444) and the applicable [follow-on project](https://prosoro.tech/). The [published source collection](https://github.com/ASimpleMagic/asMenagerie/releases/tag/asprosoro-sources-2026-11-28) includes the research media, hardware references, and estimator assets.
