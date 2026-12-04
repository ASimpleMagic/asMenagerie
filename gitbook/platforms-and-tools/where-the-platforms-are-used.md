---
description: >-
  Find the lab’s shared sensing, carriers, and simulation tools and the projects
  that use them.
---

# Platforms and tools

Start here to see where a platform or tool already appears. Follow the links to the actual configuration, then use [Parts by robot](../robots-and-their-parts/robot-architecture.md) to see the rest of its assembly.

## iPhone Pro and asMagic App

The phone and app provide mobile sensing and operator interaction. In [MagiClaw](../contact-sensing-and-manipulation/asmagiclaw/handheld.md), the app records handheld demonstrations. In [asMagicKnife](../contact-sensing-and-manipulation/asmagicknife/handheld.md), it tracks the tool’s workspace pose and records the scene alongside a separate high-speed camera. The asRoBallet hardware uses an iPhone 12 Pro for visual-inertial sensing and an iOS app for operator interaction. In the [asFinger arm twin](../contact-sensing-and-manipulation/asfinger/rebot-twin.md), the iPhone 17 Pro is the wrist camera. [MagiClaw capture guide](https://doc.ancoraspring.com/asmagiclaw/tutorials/collecting-data-with-magiclaw) · [asRoBallet sensing and interaction](https://arxiv.org/html/2604.24916v1#S4) · [asMagic SDK](https://pypi.org/project/asmagic/)

## asMagicBrain Platform and asBrain Box

The [asMagicBrain Platform](asmagicbrain-platform/) is the lab’s fixed workbench. Its mounting frames let you compare a [LEAP Hand on a stand](asmagicbrain-platform/standalone-leap-hand.md) with a [LEAP Hand on a reBot wrist](asmagicbrain-platform/rebot-with-leap-hand.md). The asBrain Box belongs to the robot-side compute and I/O side of the broader asMagicBrain research. The Studio workbench shows the Box enclosure and its placement. For a deployed build, record the installed compute and interfaces by revision. [asMagicBrain research](https://ancorasir.com/wei2026asmagicbrainreconfigurable/)

## reBot B601-RS

The Seeed arm is an external carrier used in three lab setups.

| Setup                                                                                                   | What attaches to the arm                                                                                                       |
| ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| [asMagicBrain workbench](asmagicbrain-platform/rebot-arm.md)                                            | The stock gripper, or a LEAP Hand through the lab’s [wrist adapter](asmagicbrain-platform/rebot-with-leap-hand.md).            |
| [asFinger arm twin](../contact-sensing-and-manipulation/asfinger/rebot-twin.md)                         | The round pusher and phone mount through an asFinger flange adapter. Studio provides joint controls and multiple camera views. |
| [asMagicKnife arm-mounted build](../contact-sensing-and-manipulation/asmagicknife/robot-arm-mounted.md) | The blade and sensing assembly through its own bracket. Its Studio scene is a visual reference for the layout.                 |

## ASimpleMagic Studio

[Studio](https://asimplemagic.com/) is the common place to inspect how parts are assembled and try the controls each model supports. The [Studio catalog](../#studio-configurations) identifies the scene and whether it offers a visual reference, interactive controls, or a published policy.
