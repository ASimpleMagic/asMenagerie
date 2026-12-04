---
description: >-
  Exercise a right LEAP Hand on a fixed mount and inspect one finger joint at a
  time.
---

# Standalone LEAP Hand

The right LEAP Hand is fixed to its mount. The scene exposes 16 finger actuators, so you can inspect individual joint motion while the palm stays fixed.

[Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-leap)

![A standalone right LEAP Hand on its fixed workbench mount in Studio](../../.gitbook/assets/asmagicbrain-leap.png)

## Move the index finger

1. Confirm that **Entry model** is `scene_leap.xml`. Click **Run** and expand **Inspector → Controls**.
2. Move `leap_if_mcp_act` toward `0.30` rad. Orbit the hand and watch the index finger relative to the palm.
3. Click **Reset** to return to home. Use the same finger control in the [wrist-mounted LEAP Hand example](rebot-with-leap-hand.md) to compare it on a moving palm.

The finger controls use absolute joint angles in radians.
