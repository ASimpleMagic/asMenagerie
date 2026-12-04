---
description: >-
  Bend the soft cylinder from the original ProSoRo study by moving its top
  anchor.
---

# Cylinder

The Cylinder is the starting point for the family. Studio fixes the bottom surface and moves the top surface along the x-axis. The example reuses the 2,483 nodes and 12,135 tetrahedra of the published Abaqus template.

[Open in Studio](https://asimplemagic.com/?sample=asprosoro-cylinder)

<figure><img src="../../.gitbook/assets/asprosoro-cylinder.gif" alt="The soft cylinder bends side to side as its top slides above the fixed base."><figcaption></figcaption></figure>

## Try it in Studio

1. Confirm that **Entry model** is `scene_cylinder.xml`. Start the simulator with **Run**.
2. Under **Inspector → Controls**, move `lateral_displacement` to the right end. The orange reference point moves by about 2 mm while the base stays fixed. Try the other end to compare the opposite bend.
3. Choose **Reset** in the simulator to return to neutral.

The example uses the source material parameters of 0.2 MPa Young’s modulus and 0.40 Poisson’s ratio. See the research guide for the physical assembly, camera setup, and Cylinder learning assets. [Pinned Abaqus template](https://github.com/ancorasir/ProSoRo/blob/960be98c7bdf1377908af3c5463296626bb10781/templates/cylinder/template.inp) · [Research and hardware](research-and-hardware.md)
