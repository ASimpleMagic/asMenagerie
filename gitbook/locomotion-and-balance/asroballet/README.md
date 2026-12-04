---
description: >-
  Compare the two asRoBallet ball models and run the published balance and
  velocity-tracking policies.
---

# asRoBallet

asRoBallet grew out of asOverDog. Wan et al. reused parts of the quadruped's actuation, computing, and sensing stack in a humanoid chassis driven by three omni-wheels on a ball. The new body shifts the control problem from coordinating foot contacts to maintaining balance through friction at the wheel–ball and ball–floor interfaces. [asOverDog](../asoverdog/) · [asRoBallet paper, Section 2](https://arxiv.org/html/2604.24916#S2)

[Explore the BallBot base and humanoid upper-body breakdown](asroballet-architecture.md).

## Choose a configuration

Select a card to open its guide.

<table data-view="cards"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3>Floating-ball balance</h3></td><td><img src="../../.gitbook/assets/asroballet.webp" alt="" data-size="original"></td><td>The ball has its own free joint. Wheel and floor contacts couple it to the robot. Run the published station-keeping and velocity-tracking policies. <code>scene.xml</code> · <a href="https://asimplemagic.com/?sample=asroballet">Open in Studio</a></td><td><a href="floating-ball.md">floating-ball.md</a></td></tr><tr><td><h3>Ball-joint variant</h3></td><td><img src="../../.gitbook/assets/asroballet-ball-joint.webp" alt="" data-size="original"></td><td>A spherical joint connects the ball to the base. Inspect the joint and try the manual controls. <code>scene_ball_joint.xml</code> · <a href="https://asimplemagic.com/?sample=asroballet-ball-joint">Open in Studio</a></td><td><a href="ball-joint.md">ball-joint.md</a></td></tr></tbody></table>

The two full-robot links use the same project and select the scene shown on the card. **Floating-ball balance** starts paused at `upright`.

## Standalone assemblies

| Sample | What the assembly isolates | Studio |
| --- | --- | --- |
| [BallBot base with ballast](ballbot-base.md) | The sphere, three driven omni-wheels, and an inertial payload that represents the upper body at its reference pose. | [Open in Studio](https://asimplemagic.com/?sample=asroballet-ballbot) |
| [Humanoid upper body on a fixed stand](upper-body.md) | The torso, dual arms, neck, and head fixed to a stand. Exercise the ten joint actuators individually. | [Open in Studio](https://asimplemagic.com/?sample=asroballet-upper-body) |

## Compare the models

Start with the policy walkthrough so you can see how the three wheels stabilize the freely moving ball. Then open the ball-joint scene and inspect where the spherical joint appears in the MJCF. The published ONNX policies are configured for `scene.xml` and run at 100 Hz in Studio’s MuJoCo 4.0.1 simulator.

## Sources and citation

Cite Wan et al. (2026) for the humanoid ballbot and its friction-aware reinforcement learning. Record the MJCF and controller revisions when reporting a simulation run. [asRoBallet paper](https://arxiv.org/abs/2604.24916) · [Model package](../../../asroballet/) · [MJCF and MIT license](https://github.com/ASimpleMagic/mujoco_menagerie/tree/084e70b302ddcad61a96c57c31a69ad944791e12/asroballet) · [Published policy revision and licenses](https://github.com/newton-physics/newton-assets/tree/f8fb7abcbeba2318814a74f3eeb02780ad7925d6/asroballet)
