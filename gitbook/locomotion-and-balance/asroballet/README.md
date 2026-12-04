---
description: >-
  Compare the full asRoBallet configurations with the standalone BallBot base
  and humanoid upper body.
---

# asRoBallet

asRoBallet grew out of asOverDog. Wan et al. reused parts of the quadruped's actuation, computing, and sensing stack in a humanoid chassis driven by three omni-wheels on a ball. The new body shifts the control problem from coordinating foot contacts to maintaining balance through friction at the wheel–ball and ball–floor interfaces. [asOverDog](../asoverdog/) · [asRoBallet paper, Section 2](https://arxiv.org/html/2604.24916#S2)

[Explore the BallBot base and humanoid upper-body breakdown](asroballet-architecture.md).

## Choose a configuration

Select a card to open its guide.

<table data-view="cards"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3>Floating-ball balance</h3></td><td><img src="../../.gitbook/assets/asroballet.webp" alt="" data-size="original"></td><td>Balance the full robot on a free sphere using the published policies. <a href="https://asimplemagic.com/?sample=asroballet">Open in Studio</a></td><td><a href="floating-ball.md">floating-ball.md</a></td></tr><tr><td><h3>Ball-joint variant</h3></td><td><img src="../../.gitbook/assets/asroballet-ball-joint.webp" alt="" data-size="original"></td><td>Inspect the spherical joint that connects the ball to the robot’s base. <a href="https://asimplemagic.com/?sample=asroballet-ball-joint">Open in Studio</a></td><td><a href="ball-joint.md">ball-joint.md</a></td></tr><tr><td><h3>BallBot base with ballast</h3></td><td><img src="../../.gitbook/assets/asroballet-ballbot.gif" alt="BallBot balancing on its sphere" data-size="original"></td><td>Run the published policies on the sphere drive with ballast representing the upper body. <a href="https://asimplemagic.com/?sample=asroballet-ballbot">Open in Studio</a></td><td><a href="ballbot-base.md">ballbot-base.md</a></td></tr><tr><td><h3>Humanoid upper body on a fixed stand</h3></td><td><img src="../../.gitbook/assets/asroballet-upper-body.gif" alt="Arms and head moving on a fixed stand" data-size="original"></td><td>Move the arms and head using ten position actuators. <a href="https://asimplemagic.com/?sample=asroballet-upper-body">Open in Studio</a></td><td><a href="upper-body.md">upper-body.md</a></td></tr></tbody></table>

## Compare the models

The floating-ball and BallBot samples start paused at `upright`. Run the published station-keeping or velocity-tracking policy on either sample to compare the full robot with the isolated base in Studio’s MuJoCo 4.0.1 simulator.

## Sources and citation

Cite Wan et al. (2026) for the humanoid ballbot and its friction-aware reinforcement learning. Record the MJCF and controller revisions when reporting a simulation run. [asRoBallet paper](https://arxiv.org/abs/2604.24916) · [Model package](../../../asroballet/) · [MJCF and MIT license](https://github.com/ASimpleMagic/mujoco_menagerie/tree/084e70b302ddcad61a96c57c31a69ad944791e12/asroballet) · [Published policy revision and licenses](https://github.com/newton-physics/newton-assets/tree/f8fb7abcbeba2318814a74f3eeb02780ad7925d6/asroballet)
