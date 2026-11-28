---
description: Compare the Bennett, Planar, and Spherical quadruped models and run their published gaits in Studio.
---

# asOverDog

asOverDog is a quadruped with three closed-chain leg designs. Each variant has its own published gait policy. All three accept the same body-frame velocity commands in Studio’s MuJoCo 4.0.1 simulator.

## Choose a variant

### asOverDog Bennett

An overconstrained spatial four-bar linkage. This is the default asOverDog workbench.

`scene.xml` · [Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett)

![asOverDog Bennett in Studio, showing its spatial leg linkages](assets/asoverdog-bennett.png)

{% file src="assets/asoverdog-bennett.gif" %}
Animated preview
{% endfile %}

### asOverDog Planar

A planar four-bar linkage whose joints rotate about parallel axes.

`scene_planar.xml` · [Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar)

![asOverDog Planar in Studio, showing its straight leg links](assets/asoverdog-planar.png)

{% file src="assets/asoverdog-planar.gif" %}
Animated preview
{% endfile %}

### asOverDog Spherical

A spherical four-bar linkage whose hinge axes meet at a common point.

`scene_spherical.xml` · [Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical)

![asOverDog Spherical in Studio, showing its curved leg links](assets/asoverdog-spherical.png)

{% file src="assets/asoverdog-spherical.gif" %}
Animated preview
{% endfile %}

**Open in Studio** selects the variant’s entry scene and matching gait and pauses at its `home` keyframe. To switch variants inside the same project, select the scene in **Entry model** and click **Apply**.

## Run and steer the gait

1. Check that the gait label below **Entry model** matches the selected variant. Click **Run policy** to start with the default forward command of 0.35 m/s.
2. Edit the **Forward m/s**, **Lateral m/s**, and **Yaw rad/s** fields. While the gait is running, click **Set velocity** to send the new command.

   | Motion | Forward m/s | Lateral m/s | Yaw rad/s |
   | --- | ---: | ---: | ---: |
   | Walk forward | 0.35 | 0 | 0 |
   | Walk sideways | 0 | 0.22 | 0 |
   | Walk and turn | 0.35 | 0 | 0.25 |
   | Stand | 0 | 0 | 0 |

3. Read the measured velocities next to the controls. Use **Pause policy** to stop or **Reset home** to repeat the trial. After scrubbing the simulator timeline, use **Reset home** to start with fresh policy and actuator histories.

To compare the three leg designs, launch each from `home` and apply the same command. The previews show the 0.35 m/s forward run for all three variants.

## Inspect and save the project

**Controller source** opens `controller.json`, which maps each scene to its ONNX gait file. Studio evaluates the gait at 50 Hz and the shared learned Robstride actuator at 400 Hz. Use **Apply** after changing the settings. **Download ZIP** saves all three scenes, the mesh assets, gaits, and actuator weights for **Import ZIP**.

## Sources and citation

[Model package on GitHub](https://github.com/ASimpleMagic/asMenagerie/tree/main/asoverdog)

- See Chen et al. (2024) for the three leg mechanisms and their locomotion study. [Leg design paper](https://arxiv.org/abs/2407.01050)
- Specify the leg variant, MJCF revision, and gait and actuator revision when reporting results. [MJCF and Apache 2.0 license](https://github.com/ASimpleMagic/mujoco_menagerie/tree/084e70b302ddcad61a96c57c31a69ad944791e12/asoverdog) · [Published Newton gaits and actuator](https://github.com/asOverDog/asoverdog_newton/tree/1944bea98439215e2ba64c969fb345c0e4c92d02)
