---
description: Compare the ProSoRo soft robotic modules and run their deformation examples in Studio.
---

# asProSoRo

asProSoRo explores how a soft structure can sense its own deformation. In the physical devices, an internal camera tracks a marker as the body bends. Han et al. use the marker's motion to estimate the load at the base and the shape of the module. [ProSoRo Family](https://prosoro.tech/) · [Han et al.](https://doi.org/10.1002/aisy.202500444)

Start with Cylinder, then compare how the original study’s straight prisms, folded shell, compliant joint, and slotted dome bend under the same displacement command. The follow-on modules apply the exercise to tactile fingers, an end-of-robot module, and a compliant joint. [Research, hardware, and datasets](asprosoro/research-and-hardware.md)

## Choose a configuration

Each loop shows the same side-to-side displacement of up to 2 mm in either direction. Select a configuration name to open its guide.

### Original study prototypes

{% columns %}
{% column width="50%" %}
**[Cylinder](asprosoro/cylinder.md)**

<figure><img src="assets/asprosoro-cylinder.gif" alt="The soft cylinder bends side to side as its top slides above the fixed base."/></figure>

Bend the soft cylinder from the authors’ released Abaqus template. [Open in Studio](https://asimplemagic.com/?sample=asprosoro-cylinder)
{% endcolumn %}

{% column %}
**[Dome (reconstruction)](asprosoro/dome.md)**

<figure><img src="assets/asprosoro-dome.gif" alt="Ribs between the dome’s slots flex as the crown shifts sideways over the fixed ring."/></figure>

Shift the crown of a slotted shell while its base stays fixed. [Open in Studio](https://asimplemagic.com/?sample=asprosoro-dome)
{% endcolumn %}
{% endcolumns %}

{% columns %}
{% column width="50%" %}
**[Octagonal prism (reconstruction)](asprosoro/octagonal-prism.md)**

<figure><img src="assets/asprosoro-octagonal-prism.gif" alt="The eight-sided prism’s flat faces bend as its upper mount shifts sideways above a fixed lower mount."/></figure>

Watch a solid eight-sided prism bend between flat mounts. [Open in Studio](https://asimplemagic.com/?sample=asprosoro-octagonal-prism)
{% endcolumn %}

{% column %}
**[Quadrangular prism (reconstruction)](asprosoro/quadrangular-prism.md)**

<figure><img src="assets/asprosoro-quadrangular-prism.gif" alt="The square prism’s broad faces and vertical edges bend as its top moves sideways over a fixed base."/></figure>

Apply the same motion to a solid square prism. [Open in Studio](https://asimplemagic.com/?sample=asprosoro-quadrangular-prism)
{% endcolumn %}
{% endcolumns %}

{% columns %}
{% column width="50%" %}
**[Origami (reconstruction)](asprosoro/origami.md)**

<figure><img src="assets/asprosoro-origami.gif" alt="Two bands of triangular folds flex as the upper circular mount shifts above the fixed lower mount."/></figure>

Watch a hollow faceted shell flex at its folds. [Open in Studio](https://asimplemagic.com/?sample=asprosoro-origami)
{% endcolumn %}

{% column %}
**[Omni-neck (original hardware)](asprosoro/omnineck-original-hardware.md)**

<figure><img src="assets/asprosoro-omnineck-original-hardware.gif" alt="The original Omni-neck’s curved ribs bend around the central opening as the upper mount shifts above the fixed base."/></figure>

Bend a mesh generated from the archived soft-body STL. [Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck-original-hardware)
{% endcolumn %}
{% endcolumns %}

### Follow-on modules

{% columns %}
{% column width="50%" %}
**[MetaFinger](asprosoro/metafinger.md)**

<figure><img src="assets/asprosoro-metafinger.gif" alt="The long MetaFinger body bends sideways as its internal anchor moves and its mounting surface stays fixed."/></figure>

Try a lateral displacement of the finger’s internal anchor. [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger)
{% endcolumn %}

{% column %}
**[MetaFinger Surf](asprosoro/metafinger-surf.md)**

<figure><img src="assets/asprosoro-metafinger-surf.gif" alt="The surface of MetaFinger Surf flexes along the finger’s length as its internal anchor shifts sideways."/></figure>

Compare the second released finger template under the same anchor displacement. [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger-surf)
{% endcolumn %}
{% endcolumns %}

{% columns %}
{% column width="50%" %}
**[MetaBall](asprosoro/metaball.md)**

<figure><img src="assets/asprosoro-metaball.gif" alt="The rounded MetaBall deforms around its sides as the anchor moves and the base stays fixed."/></figure>

Deform the soft end-of-robot module using its full released mesh. [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball)
{% endcolumn %}

{% column %}
**[MetaBall coarsened mesh](asprosoro/metaball-coarsened.md)**

<figure><img src="assets/asprosoro-metaball-coarsened.gif" alt="The lower-resolution MetaBall bends from side to side as its anchor moves over a fixed base."/></figure>

Compare the lower-resolution MetaBall mesh under the same displacement. [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball-coarsened)
{% endcolumn %}
{% endcolumns %}

**[OmniNeck](asprosoro/omnineck.md)**

<div align="left"><figure><img src="assets/asprosoro-omnineck.gif" alt="The follow-on OmniNeck joint bends sideways as its upper anchor shifts above the fixed lower mount." width="296"/></figure></div>

Deflect the anchor of the compliant neck joint along one axis. [Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck)

![Six original ProSoRo prototypes](assets/asprosoro-prototypes.jpg)

## Run a deformation example

1. Open a configuration in Studio. Confirm the entry scene matches the configuration page and select **Run** in the simulator.
2. Open **Inspector → Controls** and move `lateral_displacement` away from zero. The control moves the anchor along the model’s x-axis by up to 2 mm in either direction. The dark base stays fixed. The orange marker shows the reference point of the moving anchor.
3. Move the slider in the opposite direction to reverse the bend. Select **Reset** in the simulator to return to the neutral position. The finite-element scenes may run below real time in the browser.

These examples use MuJoCo 4.0.1 to exercise how the mesh deforms under a prescribed lateral displacement. The experiment uses an assumed mass density and a simplified fixture. The physical camera, contact experiments, and learned force and shape estimators are described with their original data and code. [Research and hardware](asprosoro/research-and-hardware.md) · [MJCF and validation](https://github.com/ASimpleMagic/asMenagerie/tree/main/asprosoro)

The four reconstructions estimate geometry from published images and reference hardware. Original-hardware Omni-neck starts from the authors’ STL and uses a newly generated volume mesh. The five scenes use linear small-strain material approximations and were checked with repeated +2 mm, −2 mm, and neutral displacement commands. Agreement with the study’s force measurements and compatibility with the learned estimators remain unverified. [Study and supporting information](https://doi.org/10.1002/aisy.202500444) · [Model sources and validation](https://github.com/ASimpleMagic/asMenagerie/tree/main/asprosoro)

See how a two-finger gripper uses related soft-finger sensing in handheld demonstrations and robot-mounted operation. [asMagiClaw](asmagiclaw.md)
