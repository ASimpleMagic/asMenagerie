---
description: >-
  Compare the ProSoRo soft robotic modules and run their deformation examples in
  Studio.
---

# asProSoRo

asProSoRo explores how a soft structure can sense its own deformation. In the physical devices, an internal camera tracks a marker as the body bends. Han et al. use the marker's motion to estimate the load at the base and the shape of the module. [ProSoRo Family](https://prosoro.tech/) · [Han et al.](https://doi.org/10.1002/aisy.202500444)

Start with Cylinder, then compare how straight prisms, a folded shell, and a slotted dome bend under the same displacement command. The Omni-neck pair shows how the compliant joint evolved. The follow-on finger and ball modules apply the same exercise to tactile fingertips and end-of-robot sensing. [Research, hardware, and datasets](research-and-hardware.md)

## Choose a configuration

Each loop shows the same side-to-side displacement of up to 2 mm in either direction. Select a card to open its guide.

### Original study prototypes

<table data-view="cards"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Cylinder</strong></td><td><img src="../../.gitbook/assets/asprosoro-cylinder.gif" alt="" data-size="original"></td><td>Bend the soft cylinder from the authors’ released Abaqus template. <a href="https://asimplemagic.com/?sample=asprosoro-cylinder">Open in Studio</a></td><td><a href="cylinder.md">cylinder.md</a></td></tr><tr><td><strong>Octagonal prism</strong></td><td><img src="../../.gitbook/assets/asprosoro-octagonal-prism.gif" alt="" data-size="original"></td><td>Watch a solid eight-sided prism bend between flat mounts. <a href="https://asimplemagic.com/?sample=asprosoro-octagonal-prism">Open in Studio</a></td><td><a href="octagonal-prism.md">octagonal-prism.md</a></td></tr><tr><td><strong>Quadrangular prism</strong></td><td><img src="../../.gitbook/assets/asprosoro-quadrangular-prism.gif" alt="" data-size="original"></td><td>Apply the same motion to a solid square prism. <a href="https://asimplemagic.com/?sample=asprosoro-quadrangular-prism">Open in Studio</a></td><td><a href="quadrangular-prism.md">quadrangular-prism.md</a></td></tr><tr><td><strong>Origami</strong></td><td><img src="../../.gitbook/assets/asprosoro-origami.gif" alt="" data-size="original"></td><td>Watch a hollow faceted shell flex at its folds. <a href="https://asimplemagic.com/?sample=asprosoro-origami">Open in Studio</a></td><td><a href="origami.md">origami.md</a></td></tr><tr><td><strong>Dome</strong></td><td><img src="../../.gitbook/assets/asprosoro-dome.gif" alt="" data-size="original"></td><td>Shift the crown of a slotted shell while its base stays fixed. <a href="https://asimplemagic.com/?sample=asprosoro-dome">Open in Studio</a></td><td><a href="dome.md">dome.md</a></td></tr></tbody></table>

### Omni-neck variants

Compare the original hardware and the follow-on joint under the same displacement.

<table data-view="cards"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Original Omni-neck</strong></td><td><img src="../../.gitbook/assets/asprosoro-omnineck-original-hardware.gif" alt="" data-size="original"></td><td>Bend a mesh generated from the archived soft-body STL. <a href="https://asimplemagic.com/?sample=asprosoro-omnineck-original-hardware">Open in Studio</a></td><td><a href="omnineck-original-hardware.md">omnineck-original-hardware.md</a></td></tr><tr><td><strong>OmniNeck</strong></td><td><img src="../../.gitbook/assets/asprosoro-omnineck.gif" alt="" data-size="original"></td><td>Deflect the anchor of the compliant neck joint along one axis. <a href="https://asimplemagic.com/?sample=asprosoro-omnineck">Open in Studio</a></td><td><a href="omnineck.md">omnineck.md</a></td></tr></tbody></table>

### Follow-on modules

<table data-view="cards"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>MetaFinger</strong></td><td><img src="../../.gitbook/assets/asprosoro-metafinger.gif" alt="" data-size="original"></td><td>Try a lateral displacement of the finger’s internal anchor. <a href="https://asimplemagic.com/?sample=asprosoro-metafinger">Open in Studio</a></td><td><a href="metafinger.md">metafinger.md</a></td></tr><tr><td><strong>MetaFinger Surf</strong></td><td><img src="../../.gitbook/assets/asprosoro-metafinger-surf.gif" alt="" data-size="original"></td><td>Compare the second released finger template under the same anchor displacement. <a href="https://asimplemagic.com/?sample=asprosoro-metafinger-surf">Open in Studio</a></td><td><a href="metafinger-surf.md">metafinger-surf.md</a></td></tr><tr><td><strong>MetaBall</strong></td><td><img src="../../.gitbook/assets/asprosoro-metaball.gif" alt="" data-size="original"></td><td>Deform the soft end-of-robot module using its full released mesh. <a href="https://asimplemagic.com/?sample=asprosoro-metaball">Open in Studio</a></td><td><a href="metaball.md">metaball.md</a></td></tr><tr><td><strong>MetaBall coarsened mesh</strong></td><td><img src="../../.gitbook/assets/asprosoro-metaball-coarsened.gif" alt="" data-size="original"></td><td>Compare the lower-resolution MetaBall mesh under the same displacement. <a href="https://asimplemagic.com/?sample=asprosoro-metaball-coarsened">Open in Studio</a></td><td><a href="metaball-coarsened.md">metaball-coarsened.md</a></td></tr></tbody></table>

![Six original ProSoRo prototypes](../../.gitbook/assets/asprosoro-prototypes.jpg)

## Run a deformation example

1. Open a configuration in Studio. Confirm the entry scene matches the configuration page and select **Run** in the simulator.
2. Open **Inspector → Controls** and move `lateral_displacement` away from zero. The control moves the anchor along the model’s x-axis by up to 2 mm in either direction. The dark base stays fixed. The orange marker shows the reference point of the moving anchor.
3. Move the slider in the opposite direction to reverse the bend. Select **Reset** in the simulator to return to the neutral position. The finite-element scenes may run below real time in the browser.

These examples use MuJoCo 4.0.1 to exercise how the mesh deforms under a prescribed lateral displacement. The experiment uses an assumed mass density and a simplified fixture. The physical camera, contact experiments, and learned force and shape estimators are described with their original data and code. [Research and hardware](research-and-hardware.md) · [MJCF and validation](../../../asprosoro/)

The four reconstructions estimate geometry from published images and reference hardware. Original-hardware Omni-neck starts from the authors’ STL and uses a newly generated volume mesh. The five scenes use linear small-strain material approximations and were checked with repeated +2 mm, −2 mm, and neutral displacement commands. Agreement with the study’s force measurements and compatibility with the learned estimators remain unverified. [Study and supporting information](https://doi.org/10.1002/aisy.202500444) · [Model sources and validation](../../../asprosoro/)

See how a two-finger gripper uses related soft-finger sensing in handheld demonstrations and robot-mounted operation. [asMagiClaw](../asmagiclaw/)
