---
description: Exercise the front-mounted ASimpleDog hip on a fixed stand.
---

# Front-mounted leg

[Open in Studio](https://asimplemagic.com/?sample=asimpledog-front-leg)

This sample articulates the front-right leg of the **F-C0** atlas stance on a fixed stand. From the mount outward, the leg has hip abduction, hip flexion, fixed hip rotation, and knee flexion. The joint closest to the mount carries the next hip axis as it turns. [Project atlas](https://asimpledog.pages.dev/#configurations)

## Run in Studio

1. Confirm that **Entry model** is `legs/front-mounted.xml`. Select `home` from the simulator’s **Keyframe** menu and start the simulation.
2. In **Inspector → Controls**, set `hip_flexion` to +0.25 rad. Leave `hip_abduction` and `knee_flexion` at zero. Observe how the foot moves.
3. With flexion held at +0.25 rad, set `hip_abduction` to +0.25 rad. Keep the knee at zero. Repeat the same targets in the other leg to [compare hip motion](./#compare-hip-motion).

The position targets are offsets from the atlas pose. The `flexion_only` and `matched_hips` keyframes reproduce the two poses. Select `matched_abduction` to compare abduction alone at +0.20 rad. [Inspect the eight front-mounted stances](front-mounted.md)
