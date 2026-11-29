---
description: Sweep the jaws of the mounted gripper and inspect the motion from its iPhone camera.
---

# End-effector

The gripper is fixed at its mounting flange. The two fingers move through the coupled four-bar mechanism. The workbench includes the iPhone 12 Pro, holder, and cold shoe.

[Open in Studio](https://asimplemagic.com/?sample=asmagiclaw)

![Flange-mounted asMagiClaw with its iPhone 12 Pro in Studio](../assets/asmagiclaw-end-effector.png)

{% file src="../assets/asmagiclaw-end-effector.gif" %}
Animated preview
{% endfile %}

## Sweep the jaws

1. Confirm that **Entry model** is `scene.xml`. Start the simulator with **Run**.
2. Expand **Inspector → Controls**. Move `claw_beam` gradually toward `1.10` rad to open the jaws, then toward `-0.02` rad to close them.
3. Repeat from the rear camera. In **Rendering → Camera**, select `iphone_12_pro_rear`. The view points toward the fingers. Choose **Free: tumble** to return to orbit.

Use the simulator’s **Keyframe** menu to return to `home` or start with the jaws `open`.

## Reuse the assembly

Include `asmagiclaw.xml` in another MJCF project and keep its `common` and `assets` folders with it. Use **Download ZIP** in Studio to save the complete editable workbench. [Model package](https://github.com/ASimpleMagic/asMenagerie/tree/main/asmagiclaw)
