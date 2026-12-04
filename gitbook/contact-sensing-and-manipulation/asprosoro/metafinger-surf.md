---
description: >-
  Compare the second released finger template under the same anchor
  displacement.
---

# MetaFinger Surf

MetaFinger Surf is the second released finger template. It supplies its own mesh and boundary node sets. The mesh has 900 nodes and 2,663 tetrahedra.

[Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger-surf)

<figure><img src="../../.gitbook/assets/asprosoro-metafinger-surf.gif" alt="The surface of MetaFinger Surf flexes along the finger’s length as its internal anchor shifts sideways."><figcaption></figcaption></figure>

## Try it in Studio

1. Confirm that **Entry model** is `scene_metafinger_surf.xml`. Start the simulator with **Run**.
2. Under **Inspector → Controls**, move `lateral_displacement` toward either end to bend the body. Reverse the displacement, then select **Reset** to return to neutral.

Use the same slider positions as for MetaFinger and compare the deformation of the exterior surface.

[Pinned Abaqus template](https://github.com/prosoro-family/metafinger/blob/83cfd942a36b5a090eb677276d5f1c89c5eb941d/templates/metafinger_surf/metafinger_surf.inp) · [Research and hardware](research-and-hardware.md)
