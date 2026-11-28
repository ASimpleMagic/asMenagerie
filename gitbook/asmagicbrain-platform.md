---
description: Open the Embodied AI Systems workbench with the reBot Arm or LEAP Hand in ASimpleMagic Studio.
---

# asMagicBrain Platform

The asMagicBrain Platform is the shared workbench for the Embodied AI Systems course. The scenes retain the mounting frames and home poses from the course's robot viewer. They use editable simulation geometry for the optical plate, fixtures, asBrain Box and rear laptop.

## Open in Studio

| Configuration | Entry scene | What you can inspect | Studio |
| --- | --- | --- | --- |
| asMagicBrain Platform · Platform only | `scene.xml` | Fixed workbench and mounting reference sites | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-platform) |
| asMagicBrain Platform · reBot arm | `scene_rebot.xml` | Seeed B601-RS with its coupled parallel gripper | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot) |
| asMagicBrain Platform · Standalone LEAP Hand | `scene_leap.xml` | Fixed right hand with 16 actuated finger joints | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-leap) |
| asMagicBrain Platform · reBot arm with wrist-mounted LEAP Hand | `scene_rebot_leap.xml` | Six-axis B601-RS with the right LEAP Hand on the thumb-up wrist mount | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot-leap) |

The link selects the MJCF entry and opens it paused in the main simulator. Orbit the model to inspect the mounts. Select **Run**, then use **Inspector → Controls** to move the arm or fingers. **Reset** returns to home. On the reBot scenes, controls for joints 2, 3 and 4 are angle offsets from home. The LEAP controls use absolute joint angles.

To edit a scene from a local copy, open the complete `asmagicbrain_platform` folder and choose the corresponding `scene*.xml` under **Entry model**. Keep the `assets/` folder with the XML files. [Model sources and licenses](https://github.com/ASimpleMagic/asMenagerie/tree/main/asmagicbrain_platform)
