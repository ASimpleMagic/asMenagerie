---
description: Compare the two asRoBallet ball models and run the published balance and velocity-tracking policies.
---

# asRoBallet

asRoBallet grew out of asOverDog. Wan et al. reused parts of the quadruped's actuation, computing, and sensing stack in a humanoid chassis driven by three omni-wheels on a ball. The new body shifts the control problem from coordinating foot contacts to maintaining balance through friction at the wheel–ball and ball–floor interfaces. [asOverDog](asoverdog.md) · [asRoBallet paper, Section 2](https://arxiv.org/html/2604.24916#S2)

![asRoBallet balancing on a freely moving ball in Studio](assets/asroballet.png)

## Choose a configuration

| Configuration | Entry scene | What to explore | Studio |
| --- | --- | --- | --- |
| [Floating-ball balance](asroballet/floating-ball.md) | `scene.xml` | The ball has its own free joint. Wheel and floor contacts couple it to the robot. Run the published station-keeping and velocity-tracking policies. | [Open in Studio](https://asimplemagic.com/?sample=asroballet) |
| [Ball-joint variant](asroballet/ball-joint.md) | `scene_ball_joint.xml` | A spherical joint connects the ball to the base. Inspect the joint and try the manual controls. | [Open in Studio](https://asimplemagic.com/?sample=asroballet-ball-joint) |

Both links use the same project and select the scene shown in the table. **Floating-ball balance** starts paused at `upright`.

## Compare the models

Start with the policy walkthrough so you can see how the three wheels stabilize the freely moving ball. Then open the ball-joint scene and inspect where the spherical joint appears in the MJCF. The published ONNX policies are configured for `scene.xml` and run at 100 Hz in Studio’s MuJoCo 4.0.1 simulator.

## Sources and citation

Cite Wan et al. (2026) for the humanoid ballbot and its friction-aware reinforcement learning. Record the MJCF and controller revisions when reporting a simulation run. [asRoBallet paper](https://arxiv.org/abs/2604.24916) · [Model package](https://github.com/ASimpleMagic/asMenagerie/tree/main/asroballet) · [MJCF and MIT license](https://github.com/ASimpleMagic/mujoco_menagerie/tree/084e70b302ddcad61a96c57c31a69ad944791e12/asroballet) · [Published policy revision and licenses](https://github.com/newton-physics/newton-assets/tree/f8fb7abcbeba2318814a74f3eeb02780ad7925d6/asroballet)
