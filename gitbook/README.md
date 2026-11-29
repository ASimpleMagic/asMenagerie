---
description: Browse representative robots from the Design & Learning Research Group, from published systems to prototypes under development.
---

# asMenagerie

asMenagerie is the Design & Learning Research Group’s library of representative robotic systems. It brings together published research, current prototypes, and the models you can run in ASimpleMagic Studio. [Experience-Generating Physical Systems](https://ancorasir.com/songcy/research/#rm-systems)

## Robot families

### Published research systems

Start with soft sensing and manipulation, then follow the progression from quadrupedal locomotion to balancing on a ball.

| Family | Research focus | Start in Studio |
| --- | --- | --- |
| [asProSoRo](asprosoro.md) | Use internal motion to estimate the shape and load of soft modules. | [Cylinder](asprosoro/cylinder.md) |
| [asMagiClaw](asmagiclaw.md) | Use a two-finger tactile gripper for handheld demonstrations and robot-mounted manipulation. | [End-effector](asmagiclaw/end-effector.md) |
| [asOverDog](asoverdog.md) | Compare how Bennett, Planar, and Spherical leg linkages affect learned locomotion. | [Bennett](asoverdog/bennett.md) |
| [asRoBallet](asroballet.md) | Reuse parts of asOverDog in a humanoid ballbot and learn to balance and track velocity. | [Floating-ball balance](asroballet/floating-ball.md) |

### Under development

| System | Research focus | Explore |
| --- | --- | --- |
| asFinger | A parametric pusher with a phone as its wrist camera, for a robot arm or a human hand. The project generates printable parts and a MuJoCo model from one configuration. | [Source and documentation](https://github.com/asEmbodiedAISyst/asFinger) · [Design editor](https://asembodiedaisyst.github.io/asFinger/) |
| asMagicKnife System | A tactile research tool for studying food cutting in handheld demonstrations and robot-arm experiments. | [Research summary](https://ancorasir.com/zhang2027asmagicknife/) |
| ASimpleDog Series | A quadruped family for studying how limb twist and hip-joint order affect walking, turning, and joint loads across 16 configurations. | [Project site](https://asimpledog.pages.dev/) · [Research summary](https://ancorasir.com/wei2027asimpledogexploring/) |
| [asMagicBrain Platform](asmagicbrain-platform.md) | A reconfigurable platform that connects the asMagic interface to onboard robot controllers. The Studio workbench covers mounting frames and reBot arm and LEAP Hand assemblies. | [RSS workshop paper](https://ancorasir.com/wei2026asmagicbrainreconfigurable/) · [Studio workbench guide](asmagicbrain-platform/platform-only.md) |

## Research tools

- **asMagic** records and streams synchronized camera, depth, and motion data on iPhone and iPad. It also controls supported robots. [App Store](https://apps.apple.com/us/app/asmagic/id6661033548)
- **ASimpleMagic Studio** is the browser workspace for opening, editing, and running the library’s MuJoCo scenes. [Open Studio](https://asimplemagic.com/)

## Studio configurations

### Soft robots

| Configuration | Entry scene | Studio | Guide |
| --- | --- | --- | --- |
| asProSoRo · Cylinder | `scene_cylinder.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-cylinder) | [Read guide](asprosoro/cylinder.md) |
| asProSoRo · MetaFinger | `scene_metafinger.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger) | [Read guide](asprosoro/metafinger.md) |
| asProSoRo · MetaFinger Surf | `scene_metafinger_surf.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger-surf) | [Read guide](asprosoro/metafinger-surf.md) |
| asProSoRo · MetaBall | `scene_metaball.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball) | [Read guide](asprosoro/metaball.md) |
| asProSoRo · MetaBall coarsened mesh | `scene_metaball_coarsened.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball-coarsened) | [Read guide](asprosoro/metaball-coarsened.md) |
| asProSoRo · OmniNeck | `scene_omnineck.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck) | [Read guide](asprosoro/omnineck.md) |

### End-effectors

| Configuration | Entry scene | Studio | Guide |
| --- | --- | --- | --- |
| asMagiClaw · End-effector | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw) | [Read guide](asmagiclaw.md#asmagiclaw-end-effector) |
| asMagiClaw · Handheld | `scene_handheld_umi.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw-handheld) | [Read guide](asmagiclaw.md#asmagiclaw-handheld) |

### Quadrupeds

| Configuration | Entry scene | Studio | Guide |
| --- | --- | --- | --- |
| asOverDog · Bennett | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett) | [Read guide](asoverdog.md#asoverdog-bennett) |
| asOverDog · Planar | `scene_planar.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar) | [Read guide](asoverdog.md#asoverdog-planar) |
| asOverDog · Spherical | `scene_spherical.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical) | [Read guide](asoverdog.md#asoverdog-spherical) |

### Humanoids

| Configuration | Entry scene | Studio | Guide |
| --- | --- | --- | --- |
| asRoBallet · Floating-ball balance | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asroballet) | [Read guide](asroballet.md) |

### Workbenches

| Configuration | Entry scene | Studio | Guide |
| --- | --- | --- | --- |
| asMagicBrain Platform · Platform only | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-platform) | [Read guide](asmagicbrain-platform.md) |
| asMagicBrain Platform · reBot arm | `scene_rebot.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot) | [Read guide](asmagicbrain-platform.md) |
| asMagicBrain Platform · Standalone LEAP Hand | `scene_leap.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-leap) | [Read guide](asmagicbrain-platform.md) |
| asMagicBrain Platform · reBot arm with wrist-mounted LEAP Hand | `scene_rebot_leap.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot-leap) | [Read guide](asmagicbrain-platform.md) |

These tables are generated from the shared asMenagerie catalog.
[View studio-samples.json at 01acb85](https://github.com/ASimpleMagic/asMenagerie/blob/01acb85eac3798b566d3fce8e5a5cf9c54e06ff6/studio-samples.json)

## Run the research models

In a desktop browser, choose **Open in Studio** to load the matching scene as a guest. The main editor’s MuJoCo Live 4.0.1 WebAssembly simulator opens paused. For asRoBallet and asOverDog, click **Run policy** below **Entry model** to start the published ONNX policy.

## Browse and preview the catalogs

Browse the ASimpleMagic model packages and the combined DeepMind catalog on GitHub. Each ASimpleMagic model links to its guide, its MuJoCo Live scene, and its **Open in Studio** configuration.

| GitHub collection | Contents |
| --- | --- |
| [asMenagerie research models](https://github.com/ASimpleMagic/asMenagerie) | ASimpleMagic scenes, model sources, licenses, and Studio archives. |
| [Full catalog preview](https://github.com/ASimpleMagic/asMenagerie/tree/full-catalog) | The pinned DeepMind Menagerie catalog and the ASimpleMagic packages in one checkout. |
| [DeepMind Menagerie](https://github.com/google-deepmind/mujoco_menagerie#menagerie-models) | The upstream catalog and development. |

## Open a Menagerie model folder

1. Clone or download the catalog repository and locate the robot’s folder. Read its README for the scene file and any additional dependencies. Keep the included XML and assets in their original relative paths.
2. In Studio, click **Open folder** and select the complete model folder. Grant read access when prompted.
3. In **Entry model**, select the scene named in the model README, often `scene.xml`. Click **Apply** to load it in the simulator.

If your browser cannot grant folder access, ZIP the contents of the model folder and use **Import ZIP**. [Projects and saving](https://docs.asimplemagic.com/studio-workflows/projects)
