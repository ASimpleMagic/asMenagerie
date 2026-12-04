---
description: >-
  Stand in place and track a body-frame velocity command with the published
  asRoBallet policies.
---

# Floating-ball balance

The ball is a free body in `scene.xml`. Its contact with the three drive wheels and the floor is part of the balance problem. Studio opens at the `upright` keyframe with the two published ONNX policies available.

[Open in Studio](https://asimplemagic.com/?sample=asroballet)

The preview shows forward tracking with a `0.18` m/s command.

![asRoBallet balancing on its freely moving sphere while tracking a forward velocity command](../../.gitbook/assets/asroballet.gif)

## Stand in place

1. Confirm that **Entry model** is `scene.xml` and **ONNX policy** is **Station keeping**.
2. Click **Run policy**. Watch the robot balance and read the elapsed time, roll, and pitch in **Policy measurements**.
3. Click **Pause policy**, then **Reset upright** to repeat the trial.

## Track a velocity

1. Pause the policy and choose **Velocity tracking**. Studio returns the scene to `upright`.
2.  Enter a body-frame command while the policy is paused.

    | Trial         | Forward m/s | Lateral m/s | Yaw rad/s |
    | ------------- | ----------: | ----------: | --------: |
    | Preview run   |        0.18 |           0 |         0 |
    | Move and turn |        0.30 |       -0.20 |      0.35 |
3. Click **Run policy**. Compare the measured forward speed, lateral speed, and yaw rate with the command. Use **Reset upright** before another run.

## Inspect and save the controller

**Controller source** opens `controller.json`, which names the reset keyframe and both weight files. **Apply** loads project edits, and **Download ZIP** saves the scene, assets, and weights together.
