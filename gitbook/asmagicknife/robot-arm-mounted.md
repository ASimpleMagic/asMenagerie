---
description: See how the asMagicKnife sensing assembly attaches to the reBot B601-RS arm.
---

# Robot-arm mounted

The arm-mounted configuration attaches asMagicKnife to a Seeed reBot B601-RS. The mounting bracket takes the place of the handgrip, and the blade, compliant RPN, and high-speed camera move together with the follower arm. The camera still tracks the blade-end marker relative to its own frame, with the iPhone tracking workspace pose. [Manuscript, Figure 1 and section II](https://ancorasir.com/ancorasir-content/uploads/2026/11/asir-zhang2027asmagicknife-manuscript.pdf)

[Open in Studio](https://asimplemagic.com/?sample=asmagicknife-robot-arm-mounted)

## Inspect in Studio

The link opens `scene_arm_visual.xml` paused in an inspection pose. Use the free orbit view or choose `assembly_overview` or `flange_detail` in the simulator’s camera selector. The arm uses generic display geometry and has six editable hinge joints, so you can inspect the tool placement in different poses. [Model sources and credits](https://github.com/ASimpleMagic/asMenagerie/tree/main/asmagicknife)

## What the study reports

Figure 1 shows how the assembly transfers to the arm. The reported food-cutting traces come from handheld demonstrations. The authors identify comparative tests with the robot arm as future work. [Handheld demonstrations](handheld.md) · [Lab project page](https://ancorasir.com/zhang2027asmagicknife/)

[asMagicKnife family](../asmagicknife.md)
