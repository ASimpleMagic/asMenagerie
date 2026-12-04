---
description: Use the reBot arm and the wrist-mounted right LEAP Hand in one simulation.
---

# reBot arm with wrist-mounted LEAP Hand

The right LEAP Hand mounts on the B601-RS arm through a thumb-up wrist adapter. The arm positions the palm in the workspace, and the hand actuators control its finger joints.

[Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot-leap)

![The right LEAP Hand attached to the reBot wrist on the asMagicBrain workbench](../../.gitbook/assets/asmagicbrain-rebot-leap.png)

## Move the arm, then the fingers

1. Confirm that **Entry model** is `scene_rebot_leap.xml`. Click **Run** and expand **Inspector → Controls**.
2. Move `joint1` gradually toward `0.15` rad. Watch the palm follow the wrist.
3. Set `leap_if_mcp_act` to `0.30` rad and watch the index finger move relative to the palm. Use **Reset** to return both the arm and hand to home.

## Inspect the wrist connection

In `scene_rebot_leap.xml`, find `arm_flange_reference` and `leap_mount_reference` to see how the hand is placed on the flange. Compare the arm motion with the [reBot arm example](rebot-arm.md) and the finger motion with the [standalone LEAP Hand example](standalone-leap-hand.md).
