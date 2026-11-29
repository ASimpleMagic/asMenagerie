---
description: Explore lateral deformation of the reconstructed slotted ProSoRo dome.
---

# Dome (reconstruction)

Dome modules served as fingertips in the study’s soft-rigid arm experiment. The Studio scene approximates the photographed soft body as a slotted shell with an annular base and a moving crown. The nominal diameter is 72 mm and the height is 40 mm. Both use the published reference hardware as a scale for the prototype photographs. [Original project and arm experiment](https://prosoro.github.io/) · [Original study](https://doi.org/10.1002/aisy.202500444)

[Open in Studio](https://asimplemagic.com/?sample=asprosoro-dome)

<figure><img src="../assets/asprosoro-dome.gif" alt="Ribs between the dome’s slots flex as the crown shifts sideways over the fixed ring."/></figure>

## Try it in Studio

1. Confirm that **Entry model** is `scene_dome.xml` and select **Run**.
2. In **Inspector → Controls**, move `lateral_displacement` toward +2 mm and then −2 mm. Observe the ribs around the slots as the crown moves and the base remains fixed.
3. Select **Reset** to return to the neutral shape.

The physical prototype uses Shore 70A polyurethane. The scene uses a new tetrahedral mesh, a linear small-strain material approximation, and simplified mounts. Its native validation covers displacement-controlled bending with no contact. The wineglass manipulation experiment and its measurement data are documented separately. [Research and hardware](research-and-hardware.md#original-prosoro-study) · [Model sources and validation](https://github.com/ASimpleMagic/asMenagerie/tree/main/asprosoro)
