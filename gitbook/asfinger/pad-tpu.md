---
description: Inspect the separate printable TPU tip on the asFinger pad pusher.
---

# Pad pusher with TPU tip

Setting `tip_split` to 1 in the Pad preset makes the tip a separate printable part for TPU. This workbench shows the split geometry using rigid-body physics. [Source preset](https://github.com/asEmbodiedAISyst/asFinger/blob/d905870be3da33f383374f25625d633f6f16fc4b/hardware/configs/pad_finger.json) · [Tip options](https://asembodiedaisyst.github.io/asFinger/docs/user/editor/#config-select-the-components)

[Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-tpu)

## Try it in Studio

Confirm that **Entry model** is `scene_pad_tpu.xml`. Orbit the tool in the `workbench` view to locate the tip interface. Select **Run** and advance `push_slide` under **Inspector → Controls** to inspect the approach to the block.

The [Pad pusher with TPU tip and e-skin pocket](pad-tactile.md) adds clearance for sensor integration. [Family guide](../asfinger.md)
