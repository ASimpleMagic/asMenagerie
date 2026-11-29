---
description: Compare three closed-chain leg mechanisms and run their published gait policies with the same commands.
---

# asOverDog

asOverDog brings four-bar mechanisms into a whole-body locomotion study. The quadruped can be built with Bennett, Planar, or Spherical legs. In Studio, run each design's published gait policy with the same body-frame velocity command and compare how the three configurations track it. The papers examine how the leg geometry affects locomotion across tasks and terrain. [Leg design and learning study](https://arxiv.org/abs/2407.01050) · [Energy-efficiency study](https://doi.org/10.1093/jcde/qwad083)

## Choose a variant

{% tabs %}
{% tab title="Bennett" %}
![asOverDog Bennett walking forward in Studio](assets/showcase/asoverdog-bennett.webp)

[Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett)
{% endtab %}

{% tab title="Planar" %}
![asOverDog Planar walking forward in Studio](assets/showcase/asoverdog-planar.webp)

[Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar)
{% endtab %}

{% tab title="Spherical" %}
![asOverDog Spherical walking forward in Studio](assets/showcase/asoverdog-spherical.webp)

[Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical)
{% endtab %}
{% endtabs %}

### asOverDog Bennett

An overconstrained spatial four-bar linkage. Start with a straight-line run in the default variant. [Bennett example](asoverdog/bennett.md) · [Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett)

### asOverDog Planar

A planar four-bar linkage with parallel joint axes. Inspect the straight leg links and try a lateral velocity command. [Planar example](asoverdog/planar.md) · [Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar)

### asOverDog Spherical

A spherical four-bar linkage whose hinge axes meet at a common point. Inspect the curved links and apply a turning command. [Spherical example](asoverdog/spherical.md) · [Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical)

## Compare the gaits

The launch link selects the entry scene and its gait, then pauses at `home`. Use **Reset home** before each trial. Start with the same forward command in all three scenes and compare the measured velocities after the same elapsed simulation time. The three previews show this forward run.

| Trial | Forward m/s | Lateral m/s | Yaw rad/s |
| --- | ---: | ---: | ---: |
| Walk forward | 0.35 | 0 | 0 |
| Walk sideways | 0 | 0.22 | 0 |
| Walk and turn | 0.35 | 0 | 0.25 |
| Stand | 0 | 0 | 0 |

Use **Set velocity** to apply a new command while the gait is running. Each example shows the entry, policy, and controls for its trial.

The next robot in this line of research reuses parts of asOverDog's hardware and replaces its legs with a spherical drive. [asRoBallet](asroballet.md) · [asRoBallet paper, Section 2](https://arxiv.org/html/2604.24916#S2)

## Inspect the project

Select another scene under **Entry model** and click **Apply** to switch variants in the same project. **Controller source** opens `controller.json`, which maps each scene to its ONNX policy. Studio evaluates the gait at 50 Hz and the shared learned Robstride actuator at 400 Hz. **Download ZIP** saves all three scenes, the assets, and the weights together.

## Sources and citation

See Chen et al. (2024) for the three mechanisms and their locomotion study. Specify the leg variant, MJCF revision, and gait and actuator revisions when reporting results. [Leg design paper](https://arxiv.org/abs/2407.01050) · [Model package](https://github.com/ASimpleMagic/asMenagerie/tree/main/asoverdog) · [MJCF and Apache 2.0 license](https://github.com/ASimpleMagic/mujoco_menagerie/tree/084e70b302ddcad61a96c57c31a69ad944791e12/asoverdog) · [Published Newton gaits and actuator](https://github.com/asOverDog/asoverdog_newton/tree/1944bea98439215e2ba64c969fb345c0e4c92d02)
