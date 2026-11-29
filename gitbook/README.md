---
description: The Design & Learning Research Group’s library of published robots, ongoing prototypes, and research tools.
---

# asMenagerie

[Research platforms and tools](#research-tools) · [Browse the research systems catalog](catalog.md) · [Lab research overview](https://ancorasir.com/songcy/research/#rm-systems)

## Published research systems

### Sensing and manipulation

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
      <td><strong>asProSoRo</strong></td>
      <td>Soft modules that sense their shape and load.</td>
      <td><a href="asprosoro.md">asProSoRo</a></td>
      <td><a href="assets/asprosoro-prototypes.jpg">Six ProSoRo prototype modules</a></td>
    </tr>
    <tr>
      <td><strong>asMagiClaw</strong></td>
      <td>A tactile gripper with End-effector and Handheld configurations.</td>
      <td><a href="asmagiclaw.md">asMagiClaw</a></td>
      <td><a href="assets/showcase/asmagiclaw-end-effector.webp">The flange-mounted asMagiClaw opens and closes its jaws</a></td>
    </tr>
  </tbody>
</table>

### Locomotion and balance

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
      <td><strong>asOverDog</strong></td>
      <td>Compare the gaits of the Bennett, Planar, and Spherical variants.</td>
      <td><a href="asoverdog.md">asOverDog</a></td>
      <td><a href="assets/showcase/asoverdog-bennett.webp">The Bennett quadruped walks in Studio</a></td>
    </tr>
    <tr>
      <td><strong>asRoBallet</strong></td>
      <td>A humanoid ballbot that balances and tracks velocity.</td>
      <td><a href="asroballet.md">asRoBallet</a></td>
      <td><a href="assets/showcase/asroballet.webp">asRoBallet balances and rolls in Studio</a></td>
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

<a href="#workbenches" id="workbenches"></a>[asMagicBrain Studio configurations](asmagicbrain-platform.md#open-in-studio) · [asMagicBrain workshop paper](https://ancorasir.com/wei2026asmagicbrainreconfigurable/)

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

[Browse the research systems catalog](catalog.md) to find Studio samples, external projects, and research materials.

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
