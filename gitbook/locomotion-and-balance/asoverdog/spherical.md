---
description: >-
  Inspect the spherical four-bar linkage and steer its gait through a forward
  turn.
---

# Spherical

The hinge axes of the spherical four-bar leg meet at a common point. Orbit the paused scene to identify the curved leg links before running the gait.

[Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical)

![Spherical asOverDog with curved leg links in Studio](../../.gitbook/assets/asoverdog-spherical.png)

{% file src="../../.gitbook/assets/asoverdog-spherical.gif" %}
Animated preview
{% endfile %}

## Walk and turn

1. Confirm that **Entry model** is `scene_spherical.xml` and the gait label shows Spherical. Click **Reset home**, then **Run policy**.
2. Set **Forward m/s** to `0.35`, **Lateral m/s** to `0`, and **Yaw rad/s** to `0.25`. Click **Set velocity** while the policy runs.
3. Compare the measured yaw rate with the command and observe the curved path in the simulator. Click **Pause policy** and **Reset home** to repeat.

The preview shows the straight-line `0.35` m/s baseline. Use the [family comparison](./#compare-the-gaits) to apply the same turning command to the other leg designs.
