---
description: Compare a reconstructed square ProSoRo prism with the eight-sided model.
---

# Quadrangular prism (reconstruction)

This scene approximates the original study’s four-sided silicone prism as a solid square section. It measures 28.28 mm across flats and 40 mm in height. The dimensions are estimates from the prototype photographs and published Cylinder scale. The reconstruction uses a new tetrahedral mesh and simplified flat mounts. [Prototype photograph](https://prosoro.github.io/images/prototype.jpg) · [Original study](https://doi.org/10.1002/aisy.202500444)

[Open in Studio](https://asimplemagic.com/?sample=asprosoro-quadrangular-prism)

<figure><img src="../assets/asprosoro-quadrangular-prism.gif" alt="The square prism’s broad faces and vertical edges bend as its top moves sideways over a fixed base."/></figure>

## Try it in Studio

1. Confirm that **Entry model** is `scene_quadrangular_prism.xml` and select **Run**.
2. In **Inspector → Controls**, move `lateral_displacement` toward +2 mm and then −2 mm. Orbit the scene to see how the broad faces and vertical edges bend.
3. Select **Reset** to return to neutral. The [Octagonal prism](octagonal-prism.md) uses the same height, corner radius, and motion command.

The physical prototype uses clear Shore 15A silicone. The scene uses a small-strain linear model based on the study’s initial shear modulus and an assumed Poisson ratio of 0.475. It exercises displacement-controlled bending in MuJoCo 4.0.1 with gravity and contact disabled. [Research and hardware](research-and-hardware.md#original-prosoro-study) · [Model sources and validation](https://github.com/ASimpleMagic/asMenagerie/tree/main/asprosoro)
