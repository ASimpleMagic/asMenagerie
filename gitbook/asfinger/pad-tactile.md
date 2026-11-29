---
description: Explore the e-skin recess and routing geometry of the asFinger pad pusher.
---

# Pad pusher with TPU tip and e-skin pocket

The `tactile` option adds a 48 × 48 mm sensor recess, a groove for a flexible printed circuit, and a readout board pocket to the split-tip Pad design. The Studio scene demonstrates the mechanical geometry. Contact uses the same rigid-body approximation as the other workbench examples. [Source preset](https://github.com/asEmbodiedAISyst/asFinger/blob/d905870be3da33f383374f25625d633f6f16fc4b/hardware/configs/pad_finger.json) · [Tip options](https://asembodiedaisyst.github.io/asFinger/docs/user/editor/#config-select-the-components)

[Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-tactile)

## Try it in Studio

Confirm that **Entry model** is `scene_pad_tactile.xml`. Orbit the pad to inspect its recess and cable-routing features. Select **Run** and advance `push_slide` under **Inspector → Controls** to see how the tool approaches the block.

Compare it with the [Pad pusher with TPU tip](pad-tpu.md) to see which geometry is specific to the sensor option. [Family guide](../asfinger.md)
