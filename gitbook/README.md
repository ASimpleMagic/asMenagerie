---
description: Browse published research systems, MuJoCo scenes, and workspaces from ASimpleMagic.
---

# asMenagerie

Browse robot families in order of modeling scope, from controlling a single tool to assembling a complete workbench. Each family page compares its configurations and links to Studio examples.

## Robot families

| Family | Start with | What the examples add |
| --- | --- | --- |
| [asMagiClaw](asmagiclaw.md) | [End-effector](asmagiclaw/end-effector.md) | Control the jaws, then move the handheld tool and its camera together. |
| [asProSoRo](asprosoro.md) | [Cylinder](asprosoro/cylinder.md) | Hold the base fixed and move a reference anchor to deform the soft body. |
| [asRoBallet](asroballet.md) | [Floating-ball balance](asroballet/floating-ball.md) | Run a balance policy, command a velocity, and compare two ball models. |
| [asOverDog](asoverdog.md) | [Bennett](asoverdog/bennett.md) | Compare three closed-chain leg designs using the same gait command. |
| [asMagicBrain Platform](asmagicbrain-platform.md) | [Platform only](asmagicbrain-platform/platform-only.md) | Inspect the mounting frames, exercise the arm and hand separately, then use both on the same bench. |

## Published research systems

### Humanoids

| Configuration | Entry scene | Studio | Guide |
| --- | --- | --- | --- |
| asRoBallet · Floating-ball balance | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asroballet) | [Read guide](asroballet.md) |

### Quadrupeds

| Configuration | Entry scene | Studio | Guide |
| --- | --- | --- | --- |
| asOverDog · Bennett | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett) | [Read guide](asoverdog.md#asoverdog-bennett) |
| asOverDog · Planar | `scene_planar.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar) | [Read guide](asoverdog.md#asoverdog-planar) |
| asOverDog · Spherical | `scene_spherical.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical) | [Read guide](asoverdog.md#asoverdog-spherical) |

### End-effectors

| Configuration | Entry scene | Studio | Guide |
| --- | --- | --- | --- |
| asMagiClaw · End-effector | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw) | [Read guide](asmagiclaw.md#asmagiclaw-end-effector) |
| asMagiClaw · Handheld | `scene_handheld_umi.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw-handheld) | [Read guide](asmagiclaw.md#asmagiclaw-handheld) |

### Soft robots

| Configuration | Entry scene | Studio | Guide |
| --- | --- | --- | --- |
| asProSoRo · Cylinder | `scene_cylinder.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-cylinder) | [Read guide](asprosoro/cylinder.md) |
| asProSoRo · MetaFinger | `scene_metafinger.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger) | [Read guide](asprosoro/metafinger.md) |
| asProSoRo · MetaFinger Surf | `scene_metafinger_surf.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger-surf) | [Read guide](asprosoro/metafinger-surf.md) |
| asProSoRo · MetaBall | `scene_metaball.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball) | [Read guide](asprosoro/metaball.md) |
| asProSoRo · MetaBall coarsened mesh | `scene_metaball_coarsened.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball-coarsened) | [Read guide](asprosoro/metaball-coarsened.md) |
| asProSoRo · OmniNeck | `scene_omnineck.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck) | [Read guide](asprosoro/omnineck.md) |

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
