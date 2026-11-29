---
description: Bend the original Omni-neck soft body in a scene derived from the published hardware STL.
---

# Omni-neck (original hardware)

This scene uses the archived `metastructure.STL` for the original Omni-neck soft body. A new tetrahedral mesh preserves the openings in the hardware geometry. The reconstruction simplifies the bonded attachments to fixed and moving bands at the ends. The [follow-on OmniNeck](omnineck.md) uses its own published Abaqus template. [Original Omni-neck CAD](https://drive.google.com/drive/folders/1RevC7MZpQZ_LJiHtaRHkNJbVw2S0oEpt) · [Source archive](https://github.com/ASimpleMagic/asMenagerie/releases/tag/asprosoro-sources-2026-11-28)

[Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck-original-hardware)

<figure><img src="../assets/asprosoro-omnineck-original-hardware.gif" alt="The original Omni-neck’s curved ribs bend around the central opening as the upper mount shifts above the fixed base."/></figure>

## Try it in Studio

1. Confirm that **Entry model** is `scene_omnineck_original_hardware.xml` and select **Run**.
2. In **Inspector → Controls**, move `lateral_displacement` toward +2 mm and then −2 mm. Watch the curved ribs bend around the open center as the upper mount moves.
3. Select **Reset** to return to neutral.

The physical prototype uses Shore 70A polyurethane. This scene approximates the study material’s small-strain response with linear elasticity and runs a single prescribed displacement with gravity and contact disabled. The study’s original finite-element mesh and experimental measurements have their own provenance. [Research and hardware](research-and-hardware.md#original-prosoro-study) · [Model sources and validation](https://github.com/ASimpleMagic/asMenagerie/tree/main/asprosoro)
