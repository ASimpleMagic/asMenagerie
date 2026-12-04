# ASimpleDog

ASimpleDog is the Design & Learning Research Group's quadruped family for comparing fixed limb twist and proximal joint order. These Studio scenes show the nominal evaluation stances from the published design atlas.

Open the entire project in Studio and choose an entry below. Orbit around the robot or pick `oblique`, `front`, `side`, or `top` in the main simulator.

| Atlas case | Mounting | Studio entry |
| --- | --- | --- |
| S-C0 | Side-mounted | `scene_s_c0.xml` |
| S-C3 | Side-mounted | `scene_s_c3.xml` |
| S-C6 | Side-mounted | `scene_s_c6.xml` |
| S-C9 | Side-mounted | `scene_s_c9.xml` |
| S-AO | Side-mounted | `scene_s_ao.xml` |
| S-AI | Side-mounted | `scene_s_ai.xml` |
| S-RO | Side-mounted | `scene_s_ro.xml` |
| S-RI | Side-mounted | `scene_s_ri.xml` |
| F-C0 | Front-mounted | `scene_f_c0.xml` |
| F-C3 | Front-mounted | `scene_f_c3.xml` |
| F-C6 | Front-mounted | `scene_f_c6.xml` |
| F-C9 | Front-mounted | `scene_f_c9.xml` |
| F-AO | Front-mounted | `scene_f_ao.xml` |
| F-AI | Front-mounted | `scene_f_ai.xml` |
| F-RO | Front-mounted | `scene_f_ro.xml` |
| F-RI | Front-mounted | `scene_f_ri.xml` |

The meshes, colors, and assembled stance come from the project atlas. Sixteen MJCF sites preserve the atlas's joint-location markers, including the fixed hip-twist references. The sites belong to visualization group 3. [Project atlas](https://asimpledog.pages.dev/#configurations) · [Research project and manuscript](https://ancorasir.com/wei2027asimpledogexploring/)

The sixteen atlas scenes are fixed visual references. See [validation.json](validation.json) for the MuJoCo 4.0.1 checks.

## Standalone legs

| Leg | Atlas case and hip order | Studio entry |
| --- | --- | --- |
| Side-mounted | S-C0, flexion then abduction | `legs/side-mounted.xml` |
| Front-mounted | F-C0, abduction then flexion | `legs/front-mounted.xml` |

Each sample articulates the atlas’s front-right leg on a fixed stand. The hip flexion, hip abduction, and knee flexion targets use radians from the source pose. Hip rotation remains fixed at C0. Compare the `foot_reference` displacement from each leg’s own home pose, with +x forward, +y robot left, and +z up. The scenes use simplified inertias, zero gravity, and disabled contacts for kinematic inspection.

In MuJoCo 4.0.1, both samples tracked the matched position targets within 1 microradian after a 0.6 s ramp and 0.8 s hold. Repeated trials gave identical results.

## Research credit

Jinqi Wei, Haoran Sun, Mohamad Halwani, Zishang Zhang, Dunxing Zhang, Jia Pan, Fang Wan, and Chaoyang Song. *ASimpleDog: Exploring Limb Twist and Proximal Joint Ordering for Quadruped Design*. Manuscript. [Lab publication page and citation](https://ancorasir.com/wei2027asimpledogexploring/)

## License

The model package is available under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for the atlas source and Studio adaptation.
