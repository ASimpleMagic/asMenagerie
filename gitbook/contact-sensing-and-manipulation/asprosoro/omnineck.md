---
description: Deflect the anchor of the compliant neck joint along one axis.
---

# OmniNeck

OmniNeck is a compliant joint developed for motion about multiple axes. This scene holds the lower mount fixed and displaces the upper reference point along x. The follow-on template has 1,371 nodes and 4,192 tetrahedra.

[Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck)

<figure><img src="../../.gitbook/assets/asprosoro-omnineck.gif" alt="The follow-on OmniNeck joint bends sideways as its upper anchor shifts above the fixed lower mount."><figcaption></figcaption></figure>

## Try it in Studio

1. Confirm that **Entry model** is `scene_omnineck.xml`. Start the simulator with **Run**.
2. Under **Inspector → Controls**, move `lateral_displacement` toward either end to bend the body. Reverse the displacement, then select **Reset** to return to neutral.

Observe how the joint bends between its two mounting surfaces. The compiled exercise applies one lateral displacement along the x-axis.

[Pinned Abaqus template](https://github.com/prosoro-family/omnineck/blob/543279b6348259f0458dc68d851c3d81e033e961/templates/omnineck/omnineck.inp) · [Research and hardware](research-and-hardware.md)
