---
description: Explore the course workbench from its mounting frames to an integrated reBot arm and LEAP Hand.
---

# asMagicBrain Platform

The asMagicBrain Platform is a workbench for the Embodied AI Systems course. Use it to attach independently modeled components to the same bench and observe how the arm and hand move together. The optical plate, fixtures, asBrain Box, and rear laptop use editable simulation geometry with mounting frames and home poses from the course robot viewer. [Course materials](https://github.com/asEmbodiedAISyst/2026Autumn)

![The reBot arm and wrist-mounted right LEAP Hand on the asMagicBrain workbench in Studio](assets/asmagicbrain-rebot-leap.png)

## Open in Studio

Work through the configurations in order to see how the workbench is assembled. Each link opens its entry scene paused in the main simulator.

| Configuration | Entry scene | What the example adds | Studio |
| --- | --- | --- | --- |
| [Platform only](asmagicbrain-platform/platform-only.md) | `scene.xml` | Fixed workbench geometry and mounting reference sites | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-platform) |
| [reBot arm](asmagicbrain-platform/rebot-arm.md) | `scene_rebot.xml` | Six-axis Seeed B601-RS arm with a coupled parallel gripper | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot) |
| [Standalone LEAP Hand](asmagicbrain-platform/standalone-leap-hand.md) | `scene_leap.xml` | Right LEAP Hand on a fixed mount with 16 actuated finger joints | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-leap) |
| [reBot arm with wrist-mounted LEAP Hand](asmagicbrain-platform/rebot-with-leap-hand.md) | `scene_rebot_leap.xml` | Six arm axes and a right LEAP Hand on the thumb-up wrist adapter | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot-leap) |

## Compare the mounting frames

Use **Platform only** to locate the optical plate, vertical panel, and rear laptop. The `arm_base_reference` site in `platform.xml` marks the arm mount. In the integrated scene, `arm_flange_reference` and `leap_mount_reference` mark the connection from the flange to the hand. Inspect those frames before moving the model so you can relate the wrist pose to the hand’s orientation.

## Compare the controls

| Motion | Where to try it | What to watch |
| --- | --- | --- |
| Arm position | reBot arm and reBot arm with wrist-mounted LEAP Hand | Joints 2, 3, and 4 use angle offsets from home. |
| Parallel jaw travel | reBot arm | One `gripper` actuator moves the two jaws together. |
| Finger position | Both LEAP Hand scenes | Each finger actuator commands an absolute joint angle. |
| Arm and hand together | reBot arm with wrist-mounted LEAP Hand | An arm command moves the palm through the workspace. A finger command changes the joint angle relative to the palm. |

Select **Run** and expand **Inspector → Controls** to try each motion. Use **Reset** in the simulator before comparing runs.

## Reuse the workbench

Open the complete `asmagicbrain_platform` folder in Studio and select the corresponding `scene*.xml` under **Entry model**. Keep the `assets/` folder alongside the XML. The package README lists the original arm and hand sources, validation, and licenses. [Model sources and licenses](https://github.com/ASimpleMagic/asMenagerie/tree/main/asmagicbrain_platform)

The reBot arm comes from Seeed Studio. The LEAP Hand paper by Shaw, Agarwal, and Pathak explains the hand's kinematics and dexterous-manipulation experiments. [reBot model source](https://github.com/Seeed-Projects/reBot-DevArm/tree/c247ea9cb0da29cd52c31953659cc8c47e6d1a6e/Rebot_Arm_description/RS) · [LEAP Hand paper](https://www.roboticsproceedings.org/rss19/p089.html)
