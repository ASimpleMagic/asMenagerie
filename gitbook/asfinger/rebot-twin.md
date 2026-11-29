---
description: Move the reBot B601-RS from its calibration home and switch between workcell cameras in Studio.
---

# reBot B601-RS simulation twin

This scene brings the six-axis arm, the as-built round asFinger pusher, its iPhone 17 Pro, and the whiteboard and cube into Studio. The operator view shows a cutaway of the box. Use the top and wrist cameras to compare how the same motion appears from the workcell and from the tool. [Upstream simulation twin](https://asembodiedaisyst.github.io/asFinger/docs/user/simulation-twin/)

[Open in Studio](https://asimplemagic.com/?sample=asfinger-rebot-twin)

## Try it in Studio

1. Confirm that **Entry model** is `twin/scene_rebot_twin.xml`. Select **Run** in the main simulator.
2. Under **Inspector → Controls**, move one of `joint1_offset_rad` through `joint6_offset_rad`. Each slider commands an offset from −0.12 to +0.12 radians from the source calibration home. Return the slider to zero to command that joint back to home.
3. Use the camera selector to switch between `operator`, `top`, and `wrist`. Select **Reset** to restore the initial workcell state.

## Controller and validation

The Studio adaptation uses manual, torque-limited proportional–derivative joint actuators with a gravity bias set at home. Native MuJoCo 4.0.1 validation exercised each joint at both slider limits in two runs, with tracking error under 0.001 radians and an exact reset to home. The workcell uses visual arm meshes and estimated contact properties. [Model sources and validation](https://github.com/ASimpleMagic/asMenagerie/tree/main/asfinger)

The upstream Python workflow provides the calibrated `rebot-control` gravity and torque servo, camera registration, teleoperation, and episode replay with local setup data. [Upstream twin instructions](https://asembodiedaisyst.github.io/asFinger/docs/user/simulation-twin/) · [Robot calibration](https://asembodiedaisyst.github.io/asFinger/docs/user/robot-calibration/)
