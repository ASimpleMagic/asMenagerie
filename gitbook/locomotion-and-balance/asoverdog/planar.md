---
description: Inspect the planar four-bar linkage and apply a lateral command in Studio.
---

# Planar

The hinge axes in the planar four-bar leg are parallel. Orbit the robot and look at one leg from the side to see the plane of the linkage.

[Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar)

![Planar asOverDog with straight leg links in Studio](../../.gitbook/assets/asoverdog-planar.png)

{% file src="../../.gitbook/assets/asoverdog-planar.gif" %}
Animated preview
{% endfile %}

## Walk sideways

1. Confirm that **Entry model** is `scene_planar.xml` and the gait label shows Planar. Click **Reset home**, then **Run policy** to start the forward gait shown in the preview.
2. Set **Forward m/s** to `0`, **Lateral m/s** to `0.22`, and **Yaw rad/s** to `0`. Click **Set velocity**.
3. Watch the robot move sideways and compare the measured lateral speed with the command. Click **Pause policy** to stop and **Reset home** before another trial.

For a comparison at the same forward speed, use the [Bennett baseline](bennett.md#walk-forward-from-home).
