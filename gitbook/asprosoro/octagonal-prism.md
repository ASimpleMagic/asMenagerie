---
description: Explore lateral bending in a reconstructed eight-sided ProSoRo prism.
---

# Octagonal prism (reconstruction)

This scene approximates the original study’s eight-sided silicone prism. Its regular solid cross section measures 36.96 mm across flats and the body is 40 mm tall. Those dimensions come from the prototype photographs and the published Cylinder reference scale. The reconstruction uses a new tetrahedral mesh and simplified flat mounting bands. [Prototype photograph](https://prosoro.github.io/images/prototype.jpg) · [Original study](https://doi.org/10.1002/aisy.202500444)

[Open in Studio](https://asimplemagic.com/?sample=asprosoro-octagonal-prism)

<figure><img src="../assets/asprosoro-octagonal-prism.gif" alt="The eight-sided prism’s flat faces bend as its upper mount shifts sideways above a fixed lower mount."/></figure>

## Try it in Studio

1. Confirm that **Entry model** is `scene_octagonal_prism.xml` and select **Run**.
2. In **Inspector → Controls**, move `lateral_displacement` toward +2 mm, then −2 mm. Watch the flat faces bend between the fixed lower mount and the moving upper mount.
3. Select **Reset** to return to the neutral shape. Try the same command with the [Quadrangular prism](quadrangular-prism.md) to compare the two cross sections.

The physical prototype uses clear Shore 15A silicone. The scene uses a small-strain linear model based on the study’s initial shear modulus and an assumed Poisson ratio of 0.475. It exercises displacement-controlled bending in MuJoCo 4.0.1 with gravity and contact disabled. [Research and hardware](research-and-hardware.md#original-prosoro-study) · [Model sources and validation](https://github.com/ASimpleMagic/asMenagerie/tree/main/asprosoro)
