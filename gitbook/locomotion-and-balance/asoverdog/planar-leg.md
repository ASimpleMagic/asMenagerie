---
description: Inspect how parallel hinge axes keep the Planar four-bar linkage in one plane.
---

# Planar leg mechanism

[Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar-leg)

This sample mounts the front-right leg from the [full Planar quadruped](planar.md) on a fixed stand. The four-bar hinge axes are parallel. View the leg from the side and hold the hip command at zero while moving the thigh or calf. The links move in a plane. Moving the hip changes the orientation of that plane.

![The Planar linkage folds and extends in one plane on the stand](../../.gitbook/assets/asoverdog-planar-leg.gif)

## Run in Studio

1. Confirm that **Entry model** is `legs/planar.xml` and select `home` from the simulator’s **Keyframe** menu.
2. Start the simulation, open **Inspector → Controls**, and change one of `motor_hip_FR`, `motor_thigh_FR`, or `motor_calf_FR`. The commands are position offsets in radians from `home`. Start with a calf offset of +0.08 rad and keep the hip and thigh controls at zero. Try −0.08 rad to compare the other direction.
3. Watch the toe and the two passive hinges as the loop moves. Pause and select `home` before trying the same command in another variant.

Use the [full Planar sample](planar.md) for the published gait policy. [Compare the standalone legs](./#standalone-leg-mechanisms) · [Leg design study](https://arxiv.org/html/2407.01050v1#S2.SS1)
