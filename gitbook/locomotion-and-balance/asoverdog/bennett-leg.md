---
description: Inspect the spatial motion of the Bennett four-bar linkage on a fixed stand.
---

# Bennett leg mechanism

[Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett-leg)

This sample mounts the front-right leg from the [full Bennett quadruped](bennett.md) on a fixed stand. Adjacent hinge axes in the four-bar loop are skew. With the hip command held at zero, move the thigh or calf to see how the Bennett geometry guides the toe through space.

![The Bennett linkage moves the toe through a spatial path on the stand](../../.gitbook/assets/asoverdog-bennett-leg.gif)

## Run in Studio

1. Confirm that **Entry model** is `legs/bennett.xml` and select `home` from the simulator’s **Keyframe** menu.
2. Start the simulation, open **Inspector → Controls**, and change one of `motor_hip_FR`, `motor_thigh_FR`, or `motor_calf_FR`. The commands are position offsets in radians from `home`. Start with a calf offset of +0.08 rad and keep the hip and thigh controls at zero. Try −0.08 rad to compare the other direction.
3. Watch the toe and the two passive hinges as the loop moves. Pause and select `home` before trying the same command in another variant.

Use the [full Bennett sample](bennett.md) for the published gait policy. [Compare the standalone legs](./#standalone-leg-mechanisms) · [Leg design study](https://arxiv.org/html/2407.01050v1#S2.SS1)
