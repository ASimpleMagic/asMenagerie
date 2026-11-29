---
description: Browse representative robots from the Design & Learning Research Group, from published systems to prototypes under development.
---

# asMenagerie

asMenagerie is the Design & Learning Research Group’s library of representative robotic systems. It brings together published research, current prototypes, and the models you can run in ASimpleMagic Studio. [Experience-Generating Physical Systems](https://ancorasir.com/songcy/research/#rm-systems)

## Robot families

### Published research systems

Follow the progression from soft sensing and manipulation to legged locomotion and ball balancing. Each card opens the family guide.

<table data-view="cards" data-card-size="large">
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th data-hidden data-card-target data-type="content-ref"></th>
      <th data-hidden data-card-cover data-type="files"></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>asProSoRo</strong></td>
      <td>Soft modules that estimate shape and load from internal motion.</td>
      <td><a href="asprosoro.md">asProSoRo</a></td>
      <td><a href="assets/asprosoro-prototypes.jpg">Six ProSoRo prototype modules</a></td>
    </tr>
    <tr>
      <td><strong>asMagiClaw</strong></td>
      <td>A tactile gripper for handheld demonstrations and robot-mounted manipulation.</td>
      <td><a href="asmagiclaw.md">asMagiClaw</a></td>
      <td><a href="assets/showcase/asmagiclaw-end-effector.webp">End-effector moving its two jaws in Studio</a></td>
    </tr>
    <tr>
      <td><strong>asOverDog</strong></td>
      <td>Compare learned locomotion across Bennett, Planar, and Spherical leg designs.</td>
      <td><a href="asoverdog.md">asOverDog</a></td>
      <td><a href="assets/showcase/asoverdog-bennett.webp">Bennett quadruped walking in Studio</a></td>
    </tr>
    <tr>
      <td><strong>asRoBallet</strong></td>
      <td>Balance on a freely moving ball and track a velocity command.</td>
      <td><a href="asroballet.md">asRoBallet</a></td>
      <td><a href="assets/showcase/asroballet.webp">Humanoid ballbot balancing and rolling in Studio</a></td>
    </tr>
  </tbody>
</table>

### Under development

These still previews link to the project material and available workbench examples.

<table data-view="cards" data-card-size="large">
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th data-hidden data-card-target data-type="content-ref"></th>
      <th data-hidden data-card-cover data-type="files"></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>asFinger</strong></td>
      <td>A parametric pusher with a phone as its wrist camera, for robot-mounted and handheld use.</td>
      <td><a href="https://asembodiedaisyst.github.io/asFinger/editor/">asFinger</a></td>
      <td><a href="assets/showcase/asfinger.jpg">asFinger simulation twin with a phone mounted on a reBot arm</a></td>
    </tr>
    <tr>
      <td><strong>asMagicKnife System</strong></td>
      <td>Tactile sensing for food-cutting research with handheld and robot-arm experiments.</td>
      <td><a href="https://ancorasir.com/zhang2027asmagicknife/">asMagicKnife System</a></td>
      <td><a href="assets/showcase/asmagicknife.webp">Lab overview of the asMagicKnife research prototype</a></td>
    </tr>
    <tr>
      <td><strong>ASimpleDog Series</strong></td>
      <td>Sixteen quadruped configurations for studying limb geometry, turning, and joint loads.</td>
      <td><a href="https://asimpledog.pages.dev/">ASimpleDog Series</a></td>
      <td><a href="assets/showcase/asimpledog.webp">ASimpleDog limb configurations and terrain simulations</a></td>
    </tr>
    <tr>
      <td><strong>asMagicBrain Platform</strong></td>
      <td>Onboard control research and a Studio workbench for the reBot arm and LEAP Hand.</td>
      <td><a href="asmagicbrain-platform.md">asMagicBrain Platform</a></td>
      <td><a href="assets/asmagicbrain-rebot-leap.png">reBot arm and wrist-mounted LEAP Hand on the Studio workbench</a></td>
    </tr>
  </tbody>
</table>

[asFinger source](https://github.com/asEmbodiedAISyst/asFinger) · [asFinger simulation twin](https://asembodiedaisyst.github.io/asFinger/docs/user/simulation-twin/) · [ASimpleDog research summary](https://ancorasir.com/wei2027asimpledogexploring/) · [asMagicBrain workshop paper](https://ancorasir.com/wei2026asmagicbrainreconfigurable/)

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
