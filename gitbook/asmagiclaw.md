---
description: Open the asMagiClaw End-Effector and Handheld workbenches and control the jaws, pose, and iPhone camera in Studio.
---

# asMagiClaw

asMagiClaw is a motor-driven two-finger gripper for handheld demonstrations and robot mounting. Both workbenches share the four-bar jaw mechanism and an iPhone 12 Pro assembly with a cold shoe, holder, and rear camera.

## Choose a configuration

### asMagiClaw End-effector

The fixed-base workbench holds the robot flange in place while the fingers move.

`scene.xml` · [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw)

![Flange-mounted asMagiClaw with its iPhone 12 Pro in Studio](assets/asmagiclaw-end-effector.png)

{% file src="assets/asmagiclaw-end-effector.gif" %}
Animated preview
{% endfile %}

### asMagiClaw Handheld

The UMI-style workbench moves the handheld assembly and its phone through six pose axes.

`scene_handheld_umi.xml` · [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw-handheld)

![Handheld asMagiClaw with a white handle, trigger, and iPhone 12 Pro](assets/asmagiclaw-handheld.png)

{% file src="assets/asmagiclaw-handheld.gif" %}
Animated preview
{% endfile %}

**Open in Studio** loads the selected workbench in the main simulator and pauses it for inspection.

## Open and close the jaws

1. Click **Run** in the simulator and expand **Inspector → Controls**.
2. On the End-Effector, use `claw_beam`. On the Handheld, use `gripper_claw_beam`.
3. Set the target to `1.10` rad to open the jaws or `-0.02` rad to close them. Move the slider gradually for a smooth sweep.

Use the simulator’s **Keyframe** menu to return to `home` or start with the jaws `open`.

## Switch to the iPhone camera

Expand **Rendering → Camera** in the simulator’s Options panel. Select `iphone_12_pro_rear` for the End-Effector or `gripper_iphone_12_pro_rear` for the Handheld. The rear-facing view points toward the fingers. Choose **Free: tumble** to return to the orbit view.

## Move the Handheld

Open the Handheld workbench and run the simulation. In **Inspector → Controls**, use `handheld_x`, `handheld_y`, and `handheld_z` for position targets in meters. Use `handheld_roll`, `handheld_pitch`, and `handheld_yaw` for angle targets in radians.

To reproduce the lift in the preview, set `handheld_z` to `0.026` m, actuate the jaws, then return the height target to zero. The phone camera moves with the gripper. The jaw control remains independent of the pose controls.

## Reuse the model

**Download ZIP** saves the editable workbench and its assets. Use `asmagiclaw.xml` for the flange-mounted assembly or `asmagiclaw_handheld.xml` for the handheld assembly in another MJCF project. Keep the `common` and `assets` directories with the model.

## Sources and citation

[Model package on GitHub](https://github.com/ASimpleMagic/asMenagerie/tree/main/asmagiclaw)

- Cite the MagiClaw paper for the gripper design and its handheld and robot-mounted use. [MagiClaw paper](https://arxiv.org/abs/2509.19169)
- The Studio workbench uses the pinned MJCF package with the BSD 3-Clause license notice. [MJCF, validation, and license](https://github.com/ASimpleMagic/mujoco_menagerie/tree/67679147a8640d1035dfcd57d0628b17021111d1/asmagiclaw) · [Original model assets](https://github.com/asMagiClaw/magiclaw-model/tree/c71dbb9a5ab853d32190a52089064dc31c647f65)
- The Handheld pose and first-person view follow the UMI simulation setup. [UMI gripper in MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie/tree/main/umi_gripper)
