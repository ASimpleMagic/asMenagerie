---
description: Run the published station-keeping and velocity-tracking policies for the asRoBallet humanoid ballbot in Studio.
---

# asRoBallet

asRoBallet balances on a single ball driven by three omni-wheels. The Studio project opens the floating-ball scene paused at the `upright` keyframe with both published ONNX policies ready to run.

**asRoBallet · Floating-ball balance** · `scene.xml` · [Open in Studio](https://asimplemagic.com/?sample=asroballet)

The preview shows forward velocity tracking with a 0.18 m/s command.

![asRoBallet balancing on its ball in Studio](assets/asroballet.png)

{% file src="assets/asroballet.gif" %}
Animated preview
{% endfile %}

## Stand in place

1. Open the project above. Check that **Entry model** shows `scene.xml` and **ONNX policy** shows **Station keeping**.
2. Click **Run policy**. The robot balances on the ball in the main simulator. **Policy measurements** shows the elapsed simulation time, roll, and pitch.
3. Click **Pause policy** to stop. Use **Reset upright** before repeating the run.

## Track a velocity

1. Pause the run and select **Velocity tracking** in **ONNX policy**. Studio returns the scene to `upright`.
2. Enter a body-frame command while the policy is paused.

   | Run | Forward m/s | Lateral m/s | Yaw rad/s |
   | --- | ---: | ---: | ---: |
   | Showcase preview | 0.18 | 0 | 0 |
   | Move and turn | 0.30 | -0.20 | 0.35 |

3. Click **Run policy** and compare the measured forward speed, lateral speed, and yaw rate with the command. To repeat a trial from the same pose, use **Reset upright** and then **Run policy**.

## Inspect and save the project

**Controller source** opens `controller.json` in the editor. It names the reset keyframe and the two weight files. Click **Apply** to load edits to the project. **Download ZIP** saves the scene, mesh assets, settings, and weights together for **Import ZIP**.

The policies run at 100 Hz in Studio’s MuJoCo 4.0.1 simulator. Select `scene.xml` for the policy walkthrough. Its ball has a free joint, so contact with the wheels and floor couples it to the robot. The model package also includes `scene_ball_joint.xml`, which connects the ball to the base with a spherical joint.

## Sources and citation

[Model package on GitHub](https://github.com/ASimpleMagic/asMenagerie/tree/main/asroballet)

- Cite Wan et al. (2026) for the humanoid ballbot design and friction-aware reinforcement learning. [asRoBallet paper](https://arxiv.org/abs/2604.24916)
- Record the MJCF and controller revisions when reporting a simulation run. [MJCF and MIT license](https://github.com/ASimpleMagic/mujoco_menagerie/tree/084e70b302ddcad61a96c57c31a69ad944791e12/asroballet) · [Published policy revision and licenses](https://github.com/newton-physics/newton-assets/tree/f8fb7abcbeba2318814a74f3eeb02780ad7925d6/asroballet)
