---
description: Compare the lower-resolution MetaBall mesh under the same displacement.
---

# MetaBall coarsened mesh

The follow-on MetaBall release includes this coarsened template with 1,149 nodes and 3,124 tetrahedra. It uses a Young’s modulus of 5.25 MPa, compared with 5 MPa in the full mesh.

[Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball-coarsened)

<figure><img src="../../.gitbook/assets/asprosoro-metaball-coarsened.gif" alt="The lower-resolution MetaBall bends from side to side as its anchor moves over a fixed base."><figcaption></figcaption></figure>

## Try it in Studio

1. Confirm that **Entry model** is `scene_metaball_coarsened.xml`. Start the simulator with **Run**.
2. Under **Inspector → Controls**, move `lateral_displacement` toward either end to bend the body. Reverse the displacement, then select **Reset** to return to neutral.

Compare it with the full mesh using the same camera angle and slider positions. The templates differ in both mesh resolution and material stiffness.

[Pinned Abaqus template](https://github.com/prosoro-family/metaball/blob/95f1ca21f7e61986e2f3f9c5f88dead8de735b87/templates/metaball_coarsened/metaball.inp) · [Research and hardware](research-and-hardware.md)
