---
description: >-
  Move the mounted reBot arm and its coupled parallel gripper on the
  asMagicBrain workbench.
---

# reBot arm

The Seeed B601-RS arm mounts on the optical plate and carries a coupled parallel gripper. The bench provides a fixed reference for observing its joint motions.

[Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot)

![The reBot arm with its parallel gripper mounted on the asMagicBrain workbench](../../.gitbook/assets/asmagicbrain-rebot.png)

## Move the arm and gripper

1. Confirm that **Entry model** is `scene_rebot.xml`. Click **Run** and expand **Inspector → Controls**.
2. Move `joint1` gradually from home toward `0.15` rad. Watch the arm rotate at the base.
3. Move `gripper` toward `0.015` m. Watch the two jaws move together. Click **Reset** to return to home.

The controls for `joint2`, `joint3`, and `joint4` are radian offsets from home. Compare the gripper control with the individual finger controls on the [standalone LEAP Hand](standalone-leap-hand.md).
