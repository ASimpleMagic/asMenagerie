---
description: >-
  Explore the original ProSoRo research, build files, and the MetaFinger,
  MetaBall, and OmniNeck releases.
---

# Research and hardware

asProSoRo collects the [ProSoRo family](https://prosoro.tech/) of proprioceptive soft robotic modules. Each module tracks a marker inside its deformable body with a miniature camera. The marker’s motion provides a reference for estimating the load and shape of the module as it bends or makes contact.

![Six ProSoRo prototypes with cylindrical, prism, origami, neck, and dome soft structures](../../.gitbook/assets/asprosoro-prototypes.jpg)

The six prototypes from the original ProSoRo study. [Original project site](https://prosoro.github.io/)

[Read the paper](https://doi.org/10.1002/aisy.202500444) · [Browse the asMenagerie source archive](https://github.com/ASimpleMagic/asMenagerie/releases/tag/asprosoro-sources-2026-11-28)

## Original ProSoRo study

Xudong Han, Ning Guo, Ronghan Xu, Fang Wan, and Chaoyang Song introduced the family in _Advanced Intelligent Systems_ in 2025. The study aligns the motion of the internal reference frame, the force and torque measured at the base, and surface displacement in a shared representation. A multimodal variational autoencoder (MVAE) uses that representation to estimate force and shape from marker motion.

| Prototype          | Materials for inspection                                                                          | Studio guide                                        |
| ------------------ | ------------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| Cylinder           | Printed assembly STL files, a published Abaqus template, simulation data, and an MVAE checkpoint. | [Cylinder](cylinder.md)                             |
| Octagonal prism    | Prototype photographs, simulation data, and an MVAE checkpoint.                                   | [Octagonal prism](octagonal-prism.md)               |
| Quadrangular prism | Prototype photographs, simulation data, and an MVAE checkpoint.                                   | [Quadrangular prism](quadrangular-prism.md)         |
| Origami            | Prototype photographs, simulation data, and an MVAE checkpoint.                                   | [Origami](origami.md)                               |
| Omni-neck          | Printed assembly STL files, simulation data, and an MVAE checkpoint.                              | [Original Omni-neck](omnineck-original-hardware.md) |
| Dome               | Prototype photographs, simulation data, and an MVAE checkpoint.                                   | [Dome](dome.md)                                     |

The four reconstructions use estimated geometry and new finite-element meshes. The original Omni-neck scene uses the published hardware STL and a new finite-element mesh. The [follow-on OmniNeck scene](omnineck.md) uses its separately published Abaqus template.

The [original repository](https://github.com/ancorasir/ProSoRo/tree/960be98c7bdf1377908af3c5463296626bb10781) has the reproducibility notebook, simulation and training pipeline, and the cylinder template. [ProSoRo-100K](https://huggingface.co/datasets/prosoro/prosoro-100k) and [ProSoRo-MVAE](https://huggingface.co/prosoro/prosoro-mvae) provide a dataset subset and checkpoint for each prototype. The paper’s Supporting Information describes the calibrated finite-element setup. [EVOMIA](https://github.com/ancorasir/EVOMIA) supplies material-identification code and examples.

### Experiments and videos

| Experiment                        | What to look for                                                                           | Video                                                                                                                                                                                                                                 |
| --------------------------------- | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Prototype design and sensing      | The internal camera observes the marker as the soft structure deforms.                     | [ProSoRo prototypes](https://prosoro.github.io/videos/prosoro.mp4)                                                                                                                                                                    |
| Key morphing primitives           | Changing the learned latent representation produces characteristic deformations.           | [Morphing primitives](https://prosoro.github.io/videos/kmp.mp4)                                                                                                                                                                       |
| Tendon-driven motion reproduction | The apparatus follows trajectories using the motion of the internal anchor as a reference. | [Circle](https://prosoro.github.io/videos/tm_circle.mp4) · [Square](https://prosoro.github.io/videos/tm_square.mp4) · [Rose](https://prosoro.github.io/videos/tm_rose.mp4) · [Spiral](https://prosoro.github.io/videos/tm_spiral.mp4) |
| Sequential contact reasoning      | A soft-rigid arm uses Omni-neck joints and Dome fingertips while handling a wineglass.     | [Arm experiment](https://prosoro.github.io/videos/arm.mp4)                                                                                                                                                                            |

The [original project site](https://prosoro.github.io/) also shows the simulation-to-real setup, its measured and estimated signals, and the latent representation figures.

### Build the original hardware

The [hardware guide](https://sites.google.com/view/prosoro-hardware) covers the bill of materials, printing the frames, molding the soft structure, assembling the camera and lights, and calibrating the camera. The [CAD folder](https://drive.google.com/drive/folders/1wmRVAB9_HxCBaebtNFjD8KX_8jcjBp4I) contains the **Cylinder** and **Omni-neck** printed assemblies. The [electronics folder](https://drive.google.com/drive/folders/1NGweqWFEiwc18Ea31tGimZA07zFzMmGw) has the fill-light and indicator-light fabrication files and BOMs. [Hardware bill of materials](https://docs.google.com/spreadsheets/d/1BHujKqCgqyh_hBWsIL88efn9q19pucmLWpJLotCYz9c/edit)

## Follow-on modules

Xudong Han’s [ProSoRo Family site](https://prosoro.tech/) brings together three follow-on modules. Their estimators take the internal marker’s six-axis motion and estimate the base wrench and surface-node displacements. The telemetry viewers show the camera stream, marker pose, estimated load, and deformation.

### MetaFinger

MetaFinger is a soft tactile finger. The repository contains Abaqus templates for **MetaFinger** and **MetaFinger Surf**, along with a training notebook and camera-based deployment software. The two variants have separate checkpoints and mesh-node layouts.

* **Hardware** · [Assembly photograph](https://github.com/prosoro-family/metafinger/blob/main/docs/assets/assembly.jpg) · [Fusion assembly](https://a360.co/4aaVB6y) · [MakerWorld print profile](https://makerworld.com/en/models/2874437-metafinger-a-soft-robot-finger)
* **Software** · [MetaFinger source and training](https://github.com/prosoro-family/metafinger/tree/83cfd942a36b5a090eb677276d5f1c89c5eb941d) · [Telemetry viewer](https://github.com/prosoro-family/metafinger-viewer) · [Inference demo](https://huggingface.co/spaces/prosoro/fingernet-demo)
* **Weights and data** · [FingerNet](https://huggingface.co/prosoro/fingernet) · [FingerNet-Surf](https://huggingface.co/prosoro/fingernet-surf) · [FingerNet-100K](https://huggingface.co/datasets/prosoro/fingernet-100k) · [On-land and underwater images](https://huggingface.co/datasets/prosoro/fingernet-img-100k)
* **Related research** · [Soft polyhedral networks](https://doi.org/10.1177/02783649241238765) · [asMagiClaw](../asmagiclaw/)

### MetaBall

MetaBall is a soft end-of-robot module. Its STEP files cover the base, bottom, marker mount, and soft body. The hardware guide covers casting, printed parts, power and light boards, the controller, and camera calibration. The repository supplies a full simulation mesh and a coarsened mesh.

* **Hardware** · [Assembly guide and BOM](https://github.com/prosoro-family/metaball/blob/main/docs/assembly.md) · [STEP files](https://drive.google.com/drive/folders/1sVMEvZ0fE7xA3FavJFJfnwHuXMpaLqHJ) · [PCB fabrication files](https://drive.google.com/drive/folders/1VPyich8r8H6ijrCqrMxzIe2TUbrFpQG2) · [Fusion assembly](https://a360.co/4ePH4PC) · [MakerWorld print profile](https://makerworld.com/en/models/2239256-metaball-a-soft-end-of-robot-module)
* **Software** · [MetaBall source and training](https://github.com/prosoro-family/metaball/tree/95f1ca21f7e61986e2f3f9c5f88dead8de735b87) · [Telemetry viewer](https://github.com/prosoro-family/metaball-viewer) · [Inference demo](https://huggingface.co/spaces/prosoro/ballnet-demo)
* **Weights and data** · [BallNet](https://huggingface.co/prosoro/ballnet) · [BallNet-100K](https://huggingface.co/datasets/prosoro/ballnet-100k)

### OmniNeck

OmniNeck is a compliant joint for motion about multiple axes. The current repository supplies a tetrahedral mesh and deployment pipeline. Its hardware link points back to the original guide, which includes the mounting base, soft structure, and printed frames.

* **Hardware** · [Hardware guide](https://sites.google.com/view/prosoro-hardware) · [Omni-neck STL assembly](https://drive.google.com/drive/folders/1RevC7MZpQZ_LJiHtaRHkNJbVw2S0oEpt)
* **Software** · [OmniNeck source and training](https://github.com/prosoro-family/omnineck/tree/543279b6348259f0458dc68d851c3d81e033e961) · [Telemetry viewer](https://github.com/prosoro-family/omnineck-viewer) · [Inference demo](https://huggingface.co/spaces/prosoro/necknet-demo)
* **Weights and data** · [NeckNet](https://huggingface.co/prosoro/necknet) · [NeckNet-100K](https://huggingface.co/datasets/prosoro/necknet-100k)

## Source archive and citation

The [asMenagerie source archive](https://github.com/ASimpleMagic/asMenagerie/releases/tag/asprosoro-sources-2026-11-28) identifies the original files, source revisions, and checksums. It includes the original project site and media, article and supplement, hardware sources, Abaqus templates, training notebooks, telemetry viewers, demos, and published ONNX and SafeTensors weights. The archive includes revision-pinned dataset inventories. The full datasets and print profiles are available through their published catalogs above.

Cite the original paper for ProSoRo and use the citation in each model or dataset card for follow-on work. Preserve the original author credits and notices when reusing files.

```bibtex
@article{han2025anchoring,
  title   = {Anchoring Morphological Representations Unlocks Latent Proprioception in Soft Robots},
  author  = {Han, Xudong and Guo, Ning and Xu, Ronghan and Wan, Fang and Song, Chaoyang},
  journal = {Advanced Intelligent Systems},
  year    = {2025},
  volume  = {7},
  pages   = {e202500444},
  doi     = {10.1002/aisy.202500444}
}
```
