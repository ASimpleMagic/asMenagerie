---
description: The Design & Learning Research Group’s library of published robots, ongoing prototypes, and research tools.
---

# asMenagerie

[Research platforms and tools](#research-tools) · [Find a Studio model](#studio-configurations) · [Lab research overview](https://ancorasir.com/songcy/research/#rm-systems)

## Published research systems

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
      <td><a href="assets/asprosoro-origami.gif">The Origami soft shell flexes in Studio</a></td>
    </tr>
    <tr>
      <td><strong>asMagiClaw</strong></td>
      <td>A tactile gripper for manipulation. Switch between the mounted and handheld previews in the guide.</td>
      <td><a href="asmagiclaw.md">asMagiClaw</a></td>
      <td><a href="assets/showcase/asmagiclaw-end-effector.webp">End-effector moving its two jaws in Studio</a></td>
    </tr>
    <tr>
      <td><strong>asOverDog</strong></td>
      <td>Switch between Bennett, Planar, and Spherical gait previews in the guide.</td>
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
      <td><a href="assets/showcase/asmagic-app-in-use.webp">asMagic recording a MagiClaw trial in the lab’s CoRL 2025 demo</a></td>
    </tr>
    <tr>
      <td><strong>asMagicBrain Platform</strong></td>
      <td>Connect asMagic to onboard robot controllers. Explore the reBot and LEAP Hand workbench in Studio.</td>
      <td><a href="asmagicbrain-platform.md">asMagicBrain Platform guide</a></td>
      <td><a href="assets/showcase/asmagicbrain-rebot-leap.webp">reBot arm and wrist-mounted LEAP Hand on the Studio workbench</a></td>
    </tr>
    <tr>
      <td><strong>ASimpleMagic Studio</strong></td>
      <td>Open a robot, edit its MJCF, and run experiments in the browser’s MuJoCo simulator.</td>
      <td><a href="https://asimplemagic.com/">Open ASimpleMagic Studio</a></td>
      <td><a href="assets/showcase/asimplemagic-studio-in-use.webp">ASimpleMagic Studio running the asRoBallet velocity policy with the MJCF editor open</a></td>
    </tr>
  </tbody>
</table>

[asMagicBrain Studio configurations](#workbenches) · [asMagicBrain workshop paper](https://ancorasir.com/wei2026asmagicbrainreconfigurable/)

## Under development

Open a card for the project guide and research links.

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
      <td>Compare six phone-equipped pushers and move the arm-mounted tool in the reBot simulation twin.</td>
      <td><a href="asfinger.md">asFinger guide</a></td>
      <td><a href="assets/showcase/asfinger-rebot-twin.webp">asFinger simulation twin with a phone mounted on a reBot arm</a></td>
    </tr>
    <tr>
      <td><strong>asMagicKnife System</strong></td>
      <td>Vision-based deformation sensing for handheld food-cutting demonstrations and a reBot-mounted setup.</td>
      <td><a href="asmagicknife.md">asMagicKnife guide</a></td>
      <td><a href="assets/showcase/asmagicknife-handheld.webp">Studio camera orbit around the asMagicKnife handheld assembly</a></td>
    </tr>
    <tr>
      <td><strong>ASimpleDog Series</strong></td>
      <td>Compare sixteen nominal quadruped stances across the side- and front-mounted assemblies.</td>
      <td><a href="asimpledog.md">ASimpleDog Series guide</a></td>
      <td><a href="assets/showcase/asimpledog-side-mounted.webp">Studio camera orbit around the side-mounted ASimpleDog assembly</a></td>
    </tr>
  </tbody>
</table>

[asFinger source](https://github.com/asEmbodiedAISyst/asFinger) · [asFinger simulation twin](https://asembodiedaisyst.github.io/asFinger/docs/user/simulation-twin/) · [ASimpleDog research summary](https://ancorasir.com/wei2027asimpledogexploring/)

## Studio configurations

Use **Visual reference** to inspect geometry and poses, **Interactive controls** to apply manual simulation inputs, and **Published policy** to run a released controller.

### Soft robots

| Configuration | Supported use | Entry scene | Studio | Guide |
| --- | --- | --- | --- | --- |
| asProSoRo · Cylinder | Interactive controls | `scene_cylinder.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-cylinder) | [Read guide](asprosoro/cylinder.md) |
| asProSoRo · Octagonal prism | Interactive controls | `scene_octagonal_prism.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-octagonal-prism) | [Read guide](asprosoro/octagonal-prism.md) |
| asProSoRo · Quadrangular prism | Interactive controls | `scene_quadrangular_prism.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-quadrangular-prism) | [Read guide](asprosoro/quadrangular-prism.md) |
| asProSoRo · Origami | Interactive controls | `scene_origami.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-origami) | [Read guide](asprosoro/origami.md) |
| asProSoRo · Dome | Interactive controls | `scene_dome.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-dome) | [Read guide](asprosoro/dome.md) |
| asProSoRo · Original Omni-neck | Interactive controls | `scene_omnineck_original_hardware.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck-original-hardware) | [Read guide](asprosoro/omnineck-original-hardware.md) |
| asProSoRo · OmniNeck | Interactive controls | `scene_omnineck.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck) | [Read guide](asprosoro/omnineck.md) |
| asProSoRo · MetaFinger | Interactive controls | `scene_metafinger.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger) | [Read guide](asprosoro/metafinger.md) |
| asProSoRo · MetaFinger Surf | Interactive controls | `scene_metafinger_surf.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger-surf) | [Read guide](asprosoro/metafinger-surf.md) |
| asProSoRo · MetaBall | Interactive controls | `scene_metaball.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball) | [Read guide](asprosoro/metaball.md) |
| asProSoRo · MetaBall coarsened mesh | Interactive controls | `scene_metaball_coarsened.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball-coarsened) | [Read guide](asprosoro/metaball-coarsened.md) |

### End-effectors

| Configuration | Supported use | Entry scene | Studio | Guide |
| --- | --- | --- | --- | --- |
| asMagiClaw · End-effector | Interactive controls | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw) | [Read guide](asmagiclaw.md#asmagiclaw-end-effector) |
| asMagiClaw · Handheld | Interactive controls | `scene_handheld_umi.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw-handheld) | [Read guide](asmagiclaw.md#asmagiclaw-handheld) |
| asFinger · Round pusher | Interactive controls | `scene_round_pusher.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-round-pusher) | [Read guide](asfinger/round-pusher.md) |
| asFinger · Square pusher | Interactive controls | `scene_square_pusher.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-square-pusher) | [Read guide](asfinger/square-pusher.md) |
| asFinger · Pad pusher | Interactive controls | `scene_pad_pusher.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-pusher) | [Read guide](asfinger/pad-pusher.md) |
| asFinger · Pad pusher with TPU tip | Interactive controls | `scene_pad_tpu.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-tpu) | [Read guide](asfinger/pad-tpu.md) |
| asFinger · Pad pusher with TPU tip and e-skin pocket | Interactive controls | `scene_pad_tactile.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-tactile) | [Read guide](asfinger/pad-tactile.md) |
| asFinger · Round pusher with reBot RS flange | Interactive controls | `scene_rebot_rs_flange.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-rebot-rs-flange) | [Read guide](asfinger/rebot-rs-flange.md) |
| asFinger · reBot B601-RS simulation twin | Interactive controls | `twin/scene_rebot_twin.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-rebot-twin) | [Read guide](asfinger/rebot-twin.md) |
| asMagicKnife System · Handheld | Visual reference | `scene_handheld.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicknife-handheld) | [Read guide](asmagicknife/handheld.md) |
| asMagicKnife System · Robot-arm mounted | Visual reference | `scene_arm_visual.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicknife-robot-arm-mounted) | [Read guide](asmagicknife/robot-arm-mounted.md) |

### Quadrupeds

| Configuration | Supported use | Entry scene | Studio | Guide |
| --- | --- | --- | --- | --- |
| asOverDog · Bennett | Published policy | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett) | [Read guide](asoverdog.md#asoverdog-bennett) |
| asOverDog · Planar | Published policy | `scene_planar.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar) | [Read guide](asoverdog.md#asoverdog-planar) |
| asOverDog · Spherical | Published policy | `scene_spherical.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical) | [Read guide](asoverdog.md#asoverdog-spherical) |
| ASimpleDog Series · Side-mounted | Visual reference | `scene_s_c0.xml` | [Open in Studio](https://asimplemagic.com/?sample=asimpledog-side-mounted) | [Read guide](asimpledog/side-mounted.md) |
| ASimpleDog Series · Front-mounted | Visual reference | `scene_f_c0.xml` | [Open in Studio](https://asimplemagic.com/?sample=asimpledog-front-mounted) | [Read guide](asimpledog/front-mounted.md) |

### Humanoids

| Configuration | Supported use | Entry scene | Studio | Guide |
| --- | --- | --- | --- | --- |
| asRoBallet · Floating-ball balance | Published policy | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asroballet) | [Read guide](asroballet.md) |
| asRoBallet · Ball-joint variant | Interactive controls | `scene_ball_joint.xml` | [Open in Studio](https://asimplemagic.com/?sample=asroballet-ball-joint) | [Read guide](asroballet/ball-joint.md) |

### Workbenches

| Configuration | Supported use | Entry scene | Studio | Guide |
| --- | --- | --- | --- | --- |
| asMagicBrain Platform · Platform only | Visual reference | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-platform) | [Read guide](asmagicbrain-platform.md) |
| asMagicBrain Platform · reBot arm | Interactive controls | `scene_rebot.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot) | [Read guide](asmagicbrain-platform.md) |
| asMagicBrain Platform · Standalone LEAP Hand | Interactive controls | `scene_leap.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-leap) | [Read guide](asmagicbrain-platform.md) |
| asMagicBrain Platform · reBot arm with wrist-mounted LEAP Hand | Interactive controls | `scene_rebot_leap.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot-leap) | [Read guide](asmagicbrain-platform.md) |

These tables are generated from the shared asMenagerie catalog.
[View studio-samples.json at 3565604](https://github.com/ASimpleMagic/asMenagerie/blob/356560449cf3ebe4b0d77bbfc15556df9343e976/studio-samples.json)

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
