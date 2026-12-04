---
description: Load the alternate asRoBallet scene and inspect the spherical joint that connects the ball to the base.
---

# Ball-joint variant

This scene connects the ball to the robot base through `torso_ball_joint`. The joint lets the ball rotate about its anchor. The robot base still has its own free joint.

[Open in Studio](https://asimplemagic.com/?sample=asroballet-ball-joint)

## Load and inspect the alternate scene

1. Confirm that Studio opens paused with `scene_ball_joint.xml` selected under **Entry model**.
2. Keep the simulator paused and orbit the robot to see the ball and wheel arrangement.
3. Open `asRoBallet.xml` from the file explorer and find `torso_ball_joint`. Its `type="ball"` entry defines the spherical connection.
4. To try the manual actuators, start the simulation and open **Inspector → Controls**. The published policy walkthrough uses the [floating-ball scene](floating-ball.md).
5. For comparison, open `asRoBallet_floating_ball.xml` and find the joint on the separate ball body. Select `scene.xml` and click **Apply**, or [open the floating-ball project](https://asimplemagic.com/?sample=asroballet).

[Ball-joint MJCF](https://github.com/ASimpleMagic/asMenagerie/blob/main/asroballet/asRoBallet.xml)
