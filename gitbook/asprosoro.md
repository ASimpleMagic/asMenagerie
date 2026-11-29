---
description: Compare the ProSoRo soft robotic modules and run their deformation examples in Studio.
---

# asProSoRo

asProSoRo explores how a soft structure can sense its own deformation. In the physical devices, an internal camera tracks a marker as the body bends. Han et al. use the marker's motion to estimate the load at the base and the shape of the module. [ProSoRo Family](https://prosoro.tech/) · [Han et al.](https://doi.org/10.1002/aisy.202500444)

![Six original ProSoRo prototypes](assets/asprosoro-prototypes.jpg)

Start with Cylinder, then compare how the original study’s straight prisms, folded shell, compliant joint, and slotted dome bend under the same displacement command. The follow-on modules apply the exercise to tactile fingers, an end-of-robot module, and a compliant joint. [Research, hardware, and datasets](asprosoro/research-and-hardware.md)

## Choose a configuration

### Original study prototypes

| Configuration | Exercise | Studio |
| --- | --- | --- |
| [Cylinder](asprosoro/cylinder.md) | Bend the soft cylinder from the authors’ released Abaqus template. | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-cylinder) |
| [Octagonal prism (reconstruction)](asprosoro/octagonal-prism.md) | Watch a solid eight-sided prism bend between flat mounts. | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-octagonal-prism) |
| [Quadrangular prism (reconstruction)](asprosoro/quadrangular-prism.md) | Apply the same motion to a solid square prism. | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-quadrangular-prism) |
| [Origami (reconstruction)](asprosoro/origami.md) | Watch a hollow faceted shell flex at its folds. | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-origami) |
| [Omni-neck (original hardware)](asprosoro/omnineck-original-hardware.md) | Bend a mesh generated from the archived soft-body STL. | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck-original-hardware) |
| [Dome (reconstruction)](asprosoro/dome.md) | Shift the crown of a slotted shell while its base stays fixed. | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-dome) |

### Follow-on modules

| Configuration | Exercise | Studio |
| --- | --- | --- |
| [MetaFinger](asprosoro/metafinger.md) | Try a lateral displacement of the finger’s internal anchor. | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger) |
| [MetaFinger Surf](asprosoro/metafinger-surf.md) | Compare the second released finger template under the same anchor displacement. | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger-surf) |
| [MetaBall](asprosoro/metaball.md) | Deform the soft end-of-robot module using its full released mesh. | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball) |
| [MetaBall coarsened mesh](asprosoro/metaball-coarsened.md) | Compare the lower-resolution MetaBall mesh under the same displacement. | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball-coarsened) |
| [OmniNeck](asprosoro/omnineck.md) | Deflect the anchor of the compliant neck joint along one axis. | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck) |

## Run a deformation example

1. Open a configuration in Studio. Confirm the entry scene matches the configuration page and select **Run** in the simulator.
2. Open **Inspector → Controls** and move `lateral_displacement` away from zero. The control moves the anchor along the model’s x-axis by up to 2 mm in either direction. The dark base stays fixed. The orange marker shows the reference point of the moving anchor.
3. Move the slider in the opposite direction to reverse the bend. Select **Reset** in the simulator to return to the neutral position. The finite-element scenes may run below real time in the browser.

These examples use MuJoCo 4.0.1 to exercise how the mesh deforms under a prescribed lateral displacement. The experiment uses an assumed mass density and a simplified fixture. The physical camera, contact experiments, and learned force and shape estimators are described with their original data and code. [Research and hardware](asprosoro/research-and-hardware.md) · [MJCF and validation](https://github.com/ASimpleMagic/asMenagerie/tree/main/asprosoro)

The four reconstructions estimate geometry from published images and reference hardware. Original-hardware Omni-neck starts from the authors’ STL and uses a newly generated volume mesh. The five scenes use linear small-strain material approximations and were checked with repeated +2 mm, −2 mm, and neutral displacement commands. Agreement with the study’s force measurements and compatibility with the learned estimators remain unverified. [Study and supporting information](https://doi.org/10.1002/aisy.202500444) · [Model sources and validation](https://github.com/ASimpleMagic/asMenagerie/tree/main/asprosoro)

See how a two-finger gripper uses related soft-finger sensing in handheld demonstrations and robot-mounted operation. [asMagiClaw](asmagiclaw.md)
