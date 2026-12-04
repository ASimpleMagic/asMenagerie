---
description: Deform the soft end-of-robot module using its full released mesh.
---

# MetaBall

MetaBall is a soft end-of-robot module. This example uses its full mesh of 1,360 nodes and 4,019 tetrahedra. The base stays fixed while the reference point drives the coupled mounting surface.

[Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball)

<figure><img src="../../.gitbook/assets/asprosoro-metaball.gif" alt="The rounded MetaBall deforms around its sides as the anchor moves and the base stays fixed."><figcaption></figcaption></figure>

## Try it in Studio

1. Confirm that **Entry model** is `scene_metaball.xml`. Start the simulator with **Run**.
2. Under **Inspector → Controls**, move `lateral_displacement` toward either end to bend the body. Reverse the displacement, then select **Reset** to return to neutral.

Move the anchor to the right and observe the shape around the base and the sides of the module. Open MetaBall with the coarsened mesh and repeat the same displacement.

[Pinned Abaqus template](https://github.com/prosoro-family/metaball/blob/95f1ca21f7e61986e2f3f9c5f88dead8de735b87/templates/metaball/metaball.inp) · [Research and hardware](research-and-hardware.md)
