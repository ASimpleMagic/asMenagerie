---
description: >-
  Inspect the optical plate, laptop, and mounting references before adding a
  robot.
---

# Platform only

This scene contains the fixed workbench geometry and mounting sites for the other three configurations. Use it to identify where a robot would attach.

[Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-platform)

![Platform-only scene showing the optical plate, upright enclosure, and rear laptop in Studio](../../.gitbook/assets/asmagicbrain-platform.png)

## Inspect the mounting layout

1. Confirm that **Entry model** is `scene.xml`. Orbit the paused scene to find the optical plate, vertical panel, and rear laptop.
2. Open `platform.xml` in the editor’s file explorer. Find `ref_P` on the plate, `arm_base_reference` for the arm mount, and `ref_REAR` near the laptop.
3. Open the [reBot arm example](rebot-arm.md) and compare where the arm base sits relative to the plate and panel.

Use this scene as the starting point for placing components on the workbench.
