---
description: Try a lateral displacement of the finger’s internal anchor.
---

# MetaFinger

MetaFinger is a soft tactile finger. This example holds its mounting surface fixed and drives the surface coupled to the internal reference point. The mesh has 854 nodes and 2,221 tetrahedra.

[Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger)

<figure><img src="../../.gitbook/assets/asprosoro-metafinger.gif" alt="The long MetaFinger body bends sideways as its internal anchor moves and its mounting surface stays fixed."><figcaption></figcaption></figure>

## Try it in Studio

1. Confirm that **Entry model** is `scene_metafinger.xml`. Start the simulator with **Run**.
2. Under **Inspector → Controls**, move `lateral_displacement` toward either end to bend the body. Reverse the displacement, then select **Reset** to return to neutral.

Watch both the anchor and the long body as you reverse the displacement. Repeat the same motion in MetaFinger Surf to compare the two released meshes.

[Pinned Abaqus template](https://github.com/prosoro-family/metafinger/blob/83cfd942a36b5a090eb677276d5f1c89c5eb941d/templates/metafinger/metafinger.inp) · [Research and hardware](research-and-hardware.md)
