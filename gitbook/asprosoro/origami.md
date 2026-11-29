---
description: Bend a reconstructed faceted ProSoRo shell between two circular mounts.
---

# Origami (reconstruction)

The Origami prototype explores how folds change a soft body’s response to motion. The reconstruction uses a hollow shell with two bands of triangular folds and circular mounting flanges. Its nominal dimensions are 72 mm in diameter and 40 mm in height, estimated from the prototype photographs and the published hardware scale. [Prototype photograph](https://prosoro.github.io/images/prototype.jpg) · [Original study](https://doi.org/10.1002/aisy.202500444)

[Open in Studio](https://asimplemagic.com/?sample=asprosoro-origami)

<figure><img src="../assets/asprosoro-origami.gif" alt="Two bands of triangular folds flex as the upper circular mount shifts above the fixed lower mount."/></figure>

## Try it in Studio

1. Confirm that **Entry model** is `scene_origami.xml` and select **Run**.
2. In **Inspector → Controls**, move `lateral_displacement` toward +2 mm and then −2 mm. Watch how the folds and triangular panels deform between the mounts.
3. Select **Reset** to return to the neutral shape.

The physical prototype uses Shore 70A polyurethane. The tetrahedral scene uses a linear approximation to the study material’s small-strain response, simplified attachments, and a single lateral actuator. Gravity and contact are disabled. [Research and hardware](research-and-hardware.md#original-prosoro-study) · [Model sources and validation](https://github.com/ASimpleMagic/asMenagerie/tree/main/asprosoro)
