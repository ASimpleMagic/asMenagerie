---
description: >-
  Run the Bennett gait at 0.35 m/s and use it as a baseline for comparing the
  three leg designs.
---

# Bennett

The Bennett leg uses an overconstrained spatial four-bar linkage. Use this scene as the starting point for comparing the variants.

[Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett)

![Bennett asOverDog with spatial leg linkages in Studio](../../.gitbook/assets/asoverdog-bennett.png)

{% file src="../../.gitbook/assets/asoverdog-bennett.gif" %}
Animated preview
{% endfile %}

## Walk forward from home

1. Confirm that **Entry model** is `scene.xml` and the gait label shows Bennett. Click **Reset home**.
2. Set **Forward m/s** to `0.35`, **Lateral m/s** to `0`, and **Yaw rad/s** to `0`. Click **Run policy**. If you change the fields while the gait is running, click **Set velocity**.
3. Read the measured forward speed in **Policy measurements**. Use **Pause policy** to stop and **Reset home** to repeat the run, including after scrubbing the simulator timeline.

Repeat the same command in the [Planar](planar.md) and [Spherical](spherical.md) scenes to compare their response.
