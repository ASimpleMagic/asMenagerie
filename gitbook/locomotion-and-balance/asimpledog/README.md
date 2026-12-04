---
description: >-
  Compare the side-mounted and front-mounted ASimpleDog quadruped assemblies
  across sixteen nominal stances and test their hip motion on a stand.
---

# ASimpleDog Series

ASimpleDog studies how limb twist and the order of the hip joints affect quadruped locomotion. The side-mounted and front-mounted assemblies each have eight hip-rotation arrangements. The atlas samples display the public geometry in fixed nominal evaluation stances. [Project atlas](https://asimpledog.pages.dev/#configurations) · [Lab research summary](https://ancorasir.com/wei2027asimpledogexploring/)

![ASimpleDog limb configurations and examples of the locomotion evaluation terrains](../../.gitbook/assets/asimpledog.webp)

## Choose an assembly

Select a card to open its guide.

<table data-view="cards"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3>Side-mounted</h3></td><td><img src="../../.gitbook/assets/asimpledog-side-mounted.webp" alt="" data-size="original"></td><td>Hip flexion, then hip abduction. <a href="https://asimplemagic.com/?sample=asimpledog-side-mounted">Open in Studio</a></td><td><a href="side-mounted.md">side-mounted.md</a></td></tr><tr><td><h3>Front-mounted</h3></td><td><img src="../../.gitbook/assets/asimpledog-front-mounted.webp" alt="" data-size="original"></td><td>Hip abduction, then hip flexion. <a href="https://asimplemagic.com/?sample=asimpledog-front-mounted">Open in Studio</a></td><td><a href="front-mounted.md">front-mounted.md</a></td></tr></tbody></table>

Both atlas samples open the C0 arrangement. Compare that pair first, then select the same suffix in both assemblies to see how a different hip-rotation arrangement changes the stance. Use **Entry model** to select the scene and **Apply** to load it into the main simulator.

## Compare hip motion

The standalone samples use the front-right legs from the **S-C0** and **F-C0** atlas stances on the same fixed stand. Hip rotation stays fixed at the C0 arrangement. Keep the knee at zero to compare hip motion.

| Leg guide | Hip order from the mount | Studio |
| --- | --- | --- |
| [Side-mounted leg](side-mounted-leg.md) | Flexion, then abduction | [Open in Studio](https://asimplemagic.com/?sample=asimpledog-side-leg) |
| [Front-mounted leg](front-mounted-leg.md) | Abduction, then flexion | [Open in Studio](https://asimplemagic.com/?sample=asimpledog-front-leg) |

In each sample, start at `home` and set `hip_flexion` to +0.25 rad. Then hold that target and set `hip_abduction` to +0.25 rad. With both hip joints offset, the joint closest to the mount changes the direction of the next hip axis. Compare each foot’s movement relative to its own starting pose.

### Foot displacement from home

MuJoCo 4.0.1 measured the `foot_reference` point at the matched poses with the knee at zero. Each triple gives forward, robot-left, and upward displacement in millimetres relative to that leg’s own `home` pose. Robot-left is inward for these front-right legs.

| Hip targets | Side-mounted displacement (mm) | Front-mounted displacement (mm) |
| --- | --- | --- |
| Flexion +0.25 rad, abduction 0 | (+82.9, 0.0, +2.9) | (+84.3, 0.0, −0.3) |
| Flexion 0, abduction +0.20 rad | (+3.5, +43.9, +2.6) | (0.0, +67.6, −10.3) |
| Flexion +0.25 rad, abduction +0.25 rad | (+87.3, +54.7, +8.2) | (+84.3, +84.7, −11.0) |

The flexion-only command moves both feet forward by a similar amount. With both hip targets applied, the front-mounted foot moves farther inward and down, while the side-mounted foot moves inward and up. The displacements reflect each assembly’s geometry and nominal pose as well as its joint order. These fixed-stand samples isolate kinematics with simplified inertias, zero gravity, and disabled contacts.

## Read the locomotion study

During the original simulations, hip rotation was fixed and the other three joints on each leg were controlled. The study compared learned locomotion policies across terrain and velocity conditions. The physical measurements came from an RS06 actuator bench and were used for actuator identification and validation. The lab lists the manuscript as an ICRA 2027 submission under review. [Lab manuscript and video](https://ancorasir.com/wei2027asimpledogexploring/) · [Evaluation explorer](https://asimpledog.pages.dev/evaluation/) · [Actuator bench records](https://asimpledog.pages.dev/#calibration)
