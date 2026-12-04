---
description: Inspect the curved links of a four-bar mechanism whose hinge axes meet at a common point.
---

# Spherical leg mechanism

[Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical-leg)

This sample mounts the front-right leg from the [full Spherical quadruped](spherical.md) on a fixed stand. The four-bar hinge axes meet at a common point. Orbit the scene to inspect the curved links, then hold the hip command at zero and move the thigh or calf to watch the toe sweep.

![The curved Spherical linkage moves the toe back and forth on the stand](../../.gitbook/assets/asoverdog-spherical-leg.gif)

## Run in Studio

1. Confirm that **Entry model** is `legs/spherical.xml` and select `home` from the simulator’s **Keyframe** menu.
2. Start the simulation, open **Inspector → Controls**, and change one of `motor_hip_FR`, `motor_thigh_FR`, or `motor_calf_FR`. The commands are position offsets in radians from `home`. Start with a calf offset of +0.08 rad and keep the hip and thigh controls at zero. Try −0.08 rad to compare the other direction.
3. Watch the toe and the two passive hinges as the loop moves. Pause and select `home` before trying the same command in another variant.

Use the [full Spherical sample](spherical.md) for the published gait policy. [Compare the standalone legs](./#standalone-leg-mechanisms) · [Leg design study](https://arxiv.org/html/2407.01050v1#S2.SS1)
