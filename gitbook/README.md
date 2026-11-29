---
description: The Design & Learning Research Group’s library of published robots, ongoing prototypes, and research tools.
---

# asMenagerie

[Research platforms and tools](#research-tools) · [Find a Studio model](#studio-configurations) · [Lab research overview](https://ancorasir.com/songcy/research/#rm-systems)

## Published research systems

### Sensing and manipulation

{% columns %}
{% column %}
#### [asProSoRo](asprosoro.md)

Soft modules that sense their shape and load.

![Six ProSoRo prototype modules](assets/asprosoro-prototypes.jpg)
{% endcolumn %}

{% column %}
#### [asMagiClaw](asmagiclaw.md)

A tactile gripper for robots and handheld use.

{% tabs %}
{% tab title="End-effector" %}
![The flange-mounted asMagiClaw opening and closing its jaws in Studio](assets/showcase/asmagiclaw-end-effector.webp)

[Open in Studio](https://asimplemagic.com/?sample=asmagiclaw)
{% endtab %}

{% tab title="Handheld" %}
![The handheld asMagiClaw with its handle and camera moving in Studio](assets/showcase/asmagiclaw-handheld.webp)

[Open in Studio](https://asimplemagic.com/?sample=asmagiclaw-handheld)
{% endtab %}
{% endtabs %}
{% endcolumn %}
{% endcolumns %}

### Locomotion and balance

{% columns %}
{% column %}
#### [asOverDog](asoverdog.md)

Three leg linkages for comparing quadruped gaits.

{% tabs %}
{% tab title="Bennett" %}
![asOverDog Bennett walking forward in Studio](assets/showcase/asoverdog-bennett.webp)

[Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett)
{% endtab %}

{% tab title="Planar" %}
![asOverDog Planar walking forward in Studio](assets/showcase/asoverdog-planar.webp)

[Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar)
{% endtab %}

{% tab title="Spherical" %}
![asOverDog Spherical walking forward in Studio](assets/showcase/asoverdog-spherical.webp)

[Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical)
{% endtab %}
{% endtabs %}
{% endcolumn %}

{% column %}
#### [asRoBallet](asroballet.md)

A humanoid ballbot that balances and tracks velocity.

![asRoBallet balancing and rolling in Studio](assets/showcase/asroballet.webp)

[Open in Studio](https://asimplemagic.com/?sample=asroballet)
{% endcolumn %}
{% endcolumns %}

## Research platforms and tools <a href="#research-tools" id="research-tools"></a>

<table data-view="cards" data-card-size="medium">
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
      <td><strong>asMagic App</strong></td>
      <td>Capture and stream camera, depth, and motion data from an iPhone or iPad. Control supported robots from the app.</td>
      <td><a href="https://apps.apple.com/us/app/asmagic/id6661033548">asMagic on the App Store</a></td>
      <td><a href="assets/showcase/asmagic-app.webp">The asMagic Capture and Stream screens</a></td>
    </tr>
    <tr>
      <td><strong>asMagicBrain Platform</strong></td>
      <td>Connect asMagic to onboard robot controllers. Explore the reBot and LEAP Hand workbench in Studio.</td>
      <td><a href="asmagicbrain-platform.md">asMagicBrain Platform guide</a></td>
      <td><a href="assets/asmagicbrain-rebot-leap.png">reBot arm and wrist-mounted LEAP Hand on the Studio workbench</a></td>
    </tr>
    <tr>
      <td><strong>ASimpleMagic Studio</strong></td>
      <td>Open a robot, edit its MJCF, and run experiments in the browser’s MuJoCo simulator.</td>
      <td><a href="https://asimplemagic.com/">Open ASimpleMagic Studio</a></td>
      <td><a href="assets/showcase/asimplemagic-studio.jpg">The Studio simulator and model editor with asRoBallet open</a></td>
    </tr>
  </tbody>
</table>

[asMagicBrain Studio configurations](#workbenches) · [asMagicBrain workshop paper](https://ancorasir.com/wei2026asmagicbrainreconfigurable/)

## Under development

These still previews link to the projects and their research materials.

<table data-view="cards" data-card-size="medium">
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
  </tbody>
</table>

[asFinger source](https://github.com/asEmbodiedAISyst/asFinger) · [asFinger simulation twin](https://asembodiedaisyst.github.io/asFinger/docs/user/simulation-twin/) · [ASimpleDog research summary](https://ancorasir.com/wei2027asimpledogexploring/)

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
