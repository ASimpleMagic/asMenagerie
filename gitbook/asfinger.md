---
description: Compare six asFinger pushers and explore the arm-mounted reBot twin in Studio.
---

# asFinger

asFinger uses a phone as the wrist camera on a parametric pushing tool. Compare six standalone tool designs in the Studio workbench, then open the arm-mounted twin to see how the as-built round pusher and wrist camera move with the reBot B601-RS. The upstream project reports using the round iPhone 17 Pro tool on a physical reBot Arm RS. [asFinger project](https://github.com/asEmbodiedAISyst/asFinger) · [Original asFinger editor](https://asembodiedaisyst.github.io/asFinger/editor/)

## Choose a configuration

| Configuration | What to compare | Studio |
| --- | --- | --- |
| [Round pusher](asfinger/round-pusher.md) | Start with the 15 mm round rod and hemispherical tip. | [Open in Studio](https://asimplemagic.com/?sample=asfinger-round-pusher) |
| [Square pusher](asfinger/square-pusher.md) | See how a 10 mm square rod presents its flat end to the block. | [Open in Studio](https://asimplemagic.com/?sample=asfinger-square-pusher) |
| [Pad pusher](asfinger/pad-pusher.md) | Inspect the curved pad on a one-piece 22 mm square bar. | [Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-pusher) |
| [Pad pusher with TPU tip](asfinger/pad-tpu.md) | Inspect the separately printable tip and its interface with the body. | [Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-tpu) |
| [Pad pusher with TPU tip and e-skin pocket](asfinger/pad-tactile.md) | Locate the sensor recess and routing features in the geometry. | [Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-tactile) |
| [Round pusher with reBot RS flange](asfinger/rebot-rs-flange.md) | Inspect the round tool’s direct-mount plate for the reBot joint-6 rotor. | [Open in Studio](https://asimplemagic.com/?sample=asfinger-rebot-rs-flange) |
| [reBot B601-RS simulation twin](asfinger/rebot-twin.md) | Move the mounted tool with six joint controls and compare the operator, overhead, and wrist views. | [Open in Studio](https://asimplemagic.com/?sample=asfinger-rebot-twin) |

## Run the workbench

1. Open one of the six standalone tools and select **Run** in Studio’s main simulator.
2. In **Inspector → Controls**, set `push_slide` to `0.06` to move the tool 60 mm toward the block. The control ranges from 0 to 0.065 m.
3. Use the camera selector to switch from the `workbench` view to `C_main`, `C_ultrawide`, or `C_tele`. Select **Reset** before trying another push.

The standalone scenes use a generated tool, approximate rigid-body collision geometry, and a synthetic slide fixture. The phone cameras use the fields of view and frames from the source design. The upstream generator estimates part masses from geometry and density, and its camera model uses field of view and resolution. [MuJoCo export documentation](https://asembodiedaisyst.github.io/asFinger/docs/user/mjcf/)

## Design and research tools

Open the original asFinger editor to change parameters and export printable geometry. The published Python twin documents camera registration, the calibrated arm controller, and the local data needed to replay recorded episodes. [Parametric editor](https://asembodiedaisyst.github.io/asFinger/editor/) · [Upstream simulation twin documentation](https://asembodiedaisyst.github.io/asFinger/docs/user/simulation-twin/)

The workbench models use the published presets and original asFinger assets from the MIT-licensed source. The upstream notices describe the separate licenses of the third-party arm previews and Seeed reBot meshes. [Pinned source](https://github.com/asEmbodiedAISyst/asFinger/tree/d905870be3da33f383374f25625d633f6f16fc4b) · [Upstream notices](https://github.com/asEmbodiedAISyst/asFinger/blob/d905870be3da33f383374f25625d633f6f16fc4b/NOTICE)
