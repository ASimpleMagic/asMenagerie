---
description: Move the handheld gripper while watching the view from its rear camera.
---

# Handheld

The UMI-style workbench includes a handle, trigger, and iPhone 12 Pro. Pose controls move the gripper and camera together, and a separate control moves the jaws.

[Open in Studio](https://asimplemagic.com/?sample=asmagiclaw-handheld)

![Handheld asMagiClaw with a white handle, trigger, and iPhone 12 Pro](../../.gitbook/assets/asmagiclaw-handheld.png)

{% file src="../../.gitbook/assets/asmagiclaw-handheld.gif" %}
Animated preview
{% endfile %}

## Lift and close the jaws

1. Confirm that **Entry model** is `scene_handheld_umi.xml`. Start the simulator with **Run** and expand **Inspector → Controls**.
2. Raise `handheld_z` to `0.026` m. Move `gripper_claw_beam` toward `1.10` rad to open the jaws and toward `-0.02` rad to close them. Return the height target to zero.
3. Select `gripper_iphone_12_pro_rear` under **Rendering → Camera**. Repeat the lift to see how the camera moves with the gripper. Select **Free: tumble** to return to orbit.

The translation controls `handheld_x`, `handheld_y`, and `handheld_z` use meters. The rotation controls `handheld_roll`, `handheld_pitch`, and `handheld_yaw` use radians.

## Reuse the assembly

Use `asmagiclaw_handheld.xml` with its `common` and `assets` folders, or save the complete project with **Download ZIP**. The handheld pose and first-person view follow the UMI simulation setup. [UMI gripper in MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie/tree/main/umi_gripper)
