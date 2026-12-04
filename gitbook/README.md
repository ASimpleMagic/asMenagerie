---
description: >-
  The Design & Learning Research Group’s library of published robots, ongoing
  prototypes, and research tools.
---

# asMenagerie

asMenagerie is the Design & Learning Research Group’s library of robots and the parts we can build with again. Follow two research threads here. One brings contact sensing into tools for grasping, pushing, and food preparation. The other changes the mechanisms that support and move a robot, from four-bar legs to balancing on a sphere. [Lab research overview](https://ancorasir.com/songcy/research/#rm-systems)

[Platforms and tools](platforms-and-tools/where-the-platforms-are-used.md) · [Compare the systems](./#compare-the-systems) · [Research systems](./#research-systems) · [Find a Studio model](./#studio-configurations) · [Browse MuJoCo Menagerie](reference/mujoco-menagerie.md)

## Platforms and tools <a href="#research-tools" id="research-tools"></a>

The shared tools have different jobs. **asMagic** captures and streams experience. The **asMagicBrain workbench** mounts arms and tools for experiments. **Studio** lets you inspect and try the resulting models. [See which projects use each platform or tool](platforms-and-tools/where-the-platforms-are-used.md).

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th><th data-hidden data-card-cover data-type="files"></th></tr></thead><tbody><tr><td><strong>asMagic App</strong></td><td>Record and stream camera, depth, and motion data from an iPhone or iPad. The app also provides operator controls for supported robots.</td><td><a href="https://apps.apple.com/us/app/asmagic/id6661033548">https://apps.apple.com/us/app/asmagic/id6661033548</a></td><td><a href=".gitbook/assets/asmagic-app-home.webp">asmagic-app-home.webp</a></td></tr><tr><td><strong>asMagicBrain Platform</strong></td><td>Explore the course workbench with reBot and LEAP Hand configurations that share mounting geometry and control references.</td><td><a href="platforms-and-tools/asmagicbrain-platform/">asmagicbrain-platform</a></td><td><a href=".gitbook/assets/asmagicbrain-rebot-leap.webp">asmagicbrain-rebot-leap.webp</a></td></tr><tr><td><strong>ASimpleMagic Studio</strong></td><td>Inspect and edit MJCF, compare scenes, and run available policies in the browser.</td><td><a href="https://asimplemagic.com/">https://asimplemagic.com/</a></td><td><a href=".gitbook/assets/asimplemagic-studio-in-use.webp">asimplemagic-studio-in-use.webp</a></td></tr></tbody></table>

[asMagicBrain Studio configurations](./#workbenches) · [Course example with asMagic and reBot](https://github.com/asEmbodiedAISyst/2026Autumn/blob/main/2026-autumn/module-03-arm-data-for-guided-interaction/09-teleoperation-by-streaming-from-asmagic.md)

## Compare the systems

Shared parts are documented across projects. A dash marks where shared use is unverified. All eight entries have Studio configurations.

| System                                                              | Platforms and tools used                           | Shared across systems                                                           | Specific to this system                                                         |
| ------------------------------------------------------------------- | -------------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| [asMagicBrain Platform](platforms-and-tools/asmagicbrain-platform/) | **reBot B601-RS**, LEAP Hand                       | Arm model also used in asFinger and asMagicKnife                                | Workbench, hand stand, and wrist adapter                                        |
| [asProSoRo](contact-sensing-and-manipulation/asprosoro/)            | Internal camera and marker                         | **MetaFinger** design used in asMagiClaw                                        | Compliant specimens, Dome, and Omni-neck                                        |
| [asMagiClaw](contact-sensing-and-manipulation/asmagiclaw/)          | iPhone 12 Pro + **asMagic App**                    | **MetaFinger** version from the ProSoRo family                                  | Four-bar gripper with a handle or flange                                        |
| [asFinger](contact-sensing-and-manipulation/asfinger/)              | **reBot B601-RS**, iPhone 17 Pro wrist camera      | Arm model also used in the workbench and asMagicKnife                           | Round, square, and pad pushers, plus the slide fixture                          |
| [asMagicKnife](contact-sensing-and-manipulation/asmagicknife/)      | **reBot B601-RS**, iPhone 17 Pro + **asMagic App** | Arm model also used in the workbench and asFinger                               | Food-cutting tool, compliant sensing structure, and high-speed marker camera    |
| [asOverDog](locomotion-and-balance/asoverdog/)                      | Onboard compute and mobile perception              | **Compute, perception, and selected RobStride 01 motors** carried to asRoBallet | [Bennett leg](locomotion-and-balance/asoverdog/bennett-leg.md) ([Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett-leg)) · [Planar leg](locomotion-and-balance/asoverdog/planar-leg.md) ([Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar-leg)) · [Spherical leg](locomotion-and-balance/asoverdog/spherical-leg.md) ([Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical-leg)) |
| [asRoBallet](locomotion-and-balance/asroballet/)                    | iPhone 12 Pro, **asMagic App**, onboard compute    | **Compute, perception, and selected RobStride 01 motors** from asOverDog        | [BallBot base with ballast](locomotion-and-balance/asroballet/ballbot-base.md) ([Open in Studio](https://asimplemagic.com/?sample=asroballet-ballbot)) · [Fixed-stand upper body](locomotion-and-balance/asroballet/upper-body.md) ([Open in Studio](https://asimplemagic.com/?sample=asroballet-upper-body)) |
| [ASimpleDog Series](locomotion-and-balance/asimpledog/)             | Design atlas, RobStride 06 actuator test bench     | —                                                                               | [Side-mounted leg](locomotion-and-balance/asimpledog/side-mounted-leg.md) ([Open in Studio](https://asimplemagic.com/?sample=asimpledog-side-leg)) · [Front-mounted leg](locomotion-and-balance/asimpledog/front-mounted-leg.md) ([Open in Studio](https://asimplemagic.com/?sample=asimpledog-front-leg)) |

[Trace the three reBot mounts](platforms-and-tools/where-the-platforms-are-used.md#rebot-b601-rs) · [Read the assembly breakdowns](robots-and-their-parts/robot-architecture.md) · [Explore the BallBot and upper-body split](locomotion-and-balance/asroballet/asroballet-architecture.md)

## Research systems

### Contact sensing and manipulation

The lab’s DeepClaw work began with a manipulation benchmark in 2020 and added handheld data collection in 2022. The 2024 work on soft polyhedral networks gave the 2025 ProSoRo and MagiClaw studies a common way to observe deformation with a camera. The newer tools ask what can be learned from contact in two specific tasks, pushing and cutting. [DeepClaw](https://arxiv.org/abs/2005.02588) · [DeepClaw 2.0](https://doi.org/10.3389/frobt.2022.787291) · [Soft Polyhedral Networks](https://doi.org/10.1177/02783649241238765)

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th><th data-hidden data-card-cover data-type="files"></th></tr></thead><tbody><tr><td><strong>asProSoRo</strong></td><td>A camera tracks an internal marker to estimate the load and shape of a deforming body. Compare six study structures and the later finger, ball, and neck modules.</td><td><a href="contact-sensing-and-manipulation/asprosoro/">asprosoro</a></td><td><a href=".gitbook/assets/asprosoro-origami.gif">asprosoro-origami.gif</a></td></tr><tr><td><strong>asMagiClaw</strong></td><td>Camera-equipped soft fingertips sense contact. The same gripper and sensor layout carry from handheld demonstrations to a robot arm.</td><td><a href="contact-sensing-and-manipulation/asmagiclaw/">asmagiclaw</a></td><td><a href=".gitbook/assets/asmagiclaw-end-effector.webp">asmagiclaw-end-effector.webp</a></td></tr><tr><td><strong>asFinger</strong></td><td>Compare phone-equipped pushers with different contact geometry. Open the reBot simulation twin to see the tool mounted on an arm.</td><td><a href="contact-sensing-and-manipulation/asfinger/">asfinger</a></td><td><a href=".gitbook/assets/asfinger-rebot-twin.webp">asfinger-rebot-twin.webp</a></td></tr><tr><td><strong>asMagicKnife System</strong></td><td>A high-speed camera observes blade deflection during food preparation. Compare the handheld tool with the robot-arm-mounted configuration.</td><td><a href="contact-sensing-and-manipulation/asmagicknife/">asmagicknife</a></td><td><a href=".gitbook/assets/asmagicknife-handheld.webp">asmagicknife-handheld.webp</a></td></tr></tbody></table>

[ProSoRo study](https://doi.org/10.1002/aisy.202500444) · [MagiClaw paper](https://arxiv.org/abs/2509.19169) · [asFinger source](https://github.com/asEmbodiedAISyst/asFinger) · [asFinger simulation twin](https://asembodiedaisyst.github.io/asFinger/docs/user/simulation-twin/) · [asMagicKnife manuscript](https://ancorasir.com/zhang2027asmagicknife/)

### Locomotion and balance

asOverDog tests how changes to a four-bar leg affect locomotion. asRoBallet reuses some of its actuators, computing, and sensing in a new ballbot. ASimpleDog Series studies another design choice, the order and orientation of hip joints. [Overconstrained Locomotion](https://arxiv.org/abs/2310.09824v3) · [asRoBallet design](https://arxiv.org/html/2604.24916#S2) · [ASimpleDog research summary](https://ancorasir.com/wei2027asimpledogexploring/)

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th><th data-hidden data-card-cover data-type="files"></th></tr></thead><tbody><tr><td><strong>asOverDog</strong></td><td>Compare planar, Bennett, and spherical four-bar legs on one reconfigurable quadruped under common locomotion tasks.</td><td><a href="locomotion-and-balance/asoverdog/">asoverdog</a></td><td><a href=".gitbook/assets/asoverdog-bennett.webp">asoverdog-bennett.webp</a></td></tr><tr><td><strong>asRoBallet</strong></td><td>Run a learned controller that balances a humanoid on one ball and tracks velocity commands.</td><td><a href="locomotion-and-balance/asroballet/">asroballet</a></td><td><a href=".gitbook/assets/asroballet.webp">asroballet.webp</a></td></tr><tr><td><strong>ASimpleDog Series</strong></td><td>Compare sixteen nominal quadruped stances that vary fixed limb twist and the order of the hip joints.</td><td><a href="locomotion-and-balance/asimpledog/">asimpledog</a></td><td><a href=".gitbook/assets/asimpledog-side-mounted.webp">asimpledog-side-mounted.webp</a></td></tr></tbody></table>

## Studio configurations

Use **Visual reference** to inspect geometry and poses, **Interactive controls** to apply manual simulation inputs, and **Published policy** to run a released controller.

### Workbenches

| Configuration | Supported use | Entry scene | Studio | Guide |
| --- | --- | --- | --- | --- |
| asMagicBrain Platform · Platform only | Visual reference | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-platform) | [Read guide](platforms-and-tools/asmagicbrain-platform/) |
| asMagicBrain Platform · reBot arm | Interactive controls | `scene_rebot.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot) | [Read guide](platforms-and-tools/asmagicbrain-platform/) |
| asMagicBrain Platform · Standalone LEAP Hand | Interactive controls | `scene_leap.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-leap) | [Read guide](platforms-and-tools/asmagicbrain-platform/) |
| asMagicBrain Platform · reBot arm with wrist-mounted LEAP Hand | Interactive controls | `scene_rebot_leap.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot-leap) | [Read guide](platforms-and-tools/asmagicbrain-platform/) |

### Soft robots

| Configuration | Supported use | Entry scene | Studio | Guide |
| --- | --- | --- | --- | --- |
| asProSoRo · Cylinder | Interactive controls | `scene_cylinder.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-cylinder) | [Read guide](contact-sensing-and-manipulation/asprosoro/cylinder.md) |
| asProSoRo · Octagonal prism | Interactive controls | `scene_octagonal_prism.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-octagonal-prism) | [Read guide](contact-sensing-and-manipulation/asprosoro/octagonal-prism.md) |
| asProSoRo · Quadrangular prism | Interactive controls | `scene_quadrangular_prism.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-quadrangular-prism) | [Read guide](contact-sensing-and-manipulation/asprosoro/quadrangular-prism.md) |
| asProSoRo · Origami | Interactive controls | `scene_origami.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-origami) | [Read guide](contact-sensing-and-manipulation/asprosoro/origami.md) |
| asProSoRo · Dome | Interactive controls | `scene_dome.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-dome) | [Read guide](contact-sensing-and-manipulation/asprosoro/dome.md) |
| asProSoRo · Original Omni-neck | Interactive controls | `scene_omnineck_original_hardware.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck-original-hardware) | [Read guide](contact-sensing-and-manipulation/asprosoro/omnineck-original-hardware.md) |
| asProSoRo · OmniNeck | Interactive controls | `scene_omnineck.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck) | [Read guide](contact-sensing-and-manipulation/asprosoro/omnineck.md) |
| asProSoRo · MetaFinger | Interactive controls | `scene_metafinger.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger) | [Read guide](contact-sensing-and-manipulation/asprosoro/metafinger.md) |
| asProSoRo · MetaFinger Surf | Interactive controls | `scene_metafinger_surf.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger-surf) | [Read guide](contact-sensing-and-manipulation/asprosoro/metafinger-surf.md) |
| asProSoRo · MetaBall | Interactive controls | `scene_metaball.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball) | [Read guide](contact-sensing-and-manipulation/asprosoro/metaball.md) |
| asProSoRo · MetaBall coarsened mesh | Interactive controls | `scene_metaball_coarsened.xml` | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball-coarsened) | [Read guide](contact-sensing-and-manipulation/asprosoro/metaball-coarsened.md) |

### End-effectors

| Configuration | Supported use | Entry scene | Studio | Guide |
| --- | --- | --- | --- | --- |
| asMagiClaw · End-effector | Interactive controls | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw) | [Read guide](contact-sensing-and-manipulation/asmagiclaw/#asmagiclaw-end-effector) |
| asMagiClaw · Handheld | Interactive controls | `scene_handheld_umi.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw-handheld) | [Read guide](contact-sensing-and-manipulation/asmagiclaw/#asmagiclaw-handheld) |
| asFinger · Round pusher | Interactive controls | `scene_round_pusher.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-round-pusher) | [Read guide](contact-sensing-and-manipulation/asfinger/round-pusher.md) |
| asFinger · Square pusher | Interactive controls | `scene_square_pusher.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-square-pusher) | [Read guide](contact-sensing-and-manipulation/asfinger/square-pusher.md) |
| asFinger · Pad pusher | Interactive controls | `scene_pad_pusher.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-pusher) | [Read guide](contact-sensing-and-manipulation/asfinger/pad-pusher.md) |
| asFinger · Pad pusher with TPU tip | Interactive controls | `scene_pad_tpu.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-tpu) | [Read guide](contact-sensing-and-manipulation/asfinger/pad-tpu.md) |
| asFinger · Pad pusher with TPU tip and e-skin pocket | Interactive controls | `scene_pad_tactile.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-tactile) | [Read guide](contact-sensing-and-manipulation/asfinger/pad-tactile.md) |
| asFinger · Round pusher with reBot RS flange | Interactive controls | `scene_rebot_rs_flange.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-rebot-rs-flange) | [Read guide](contact-sensing-and-manipulation/asfinger/rebot-rs-flange.md) |
| asFinger · reBot B601-RS simulation twin | Interactive controls | `twin/scene_rebot_twin.xml` | [Open in Studio](https://asimplemagic.com/?sample=asfinger-rebot-twin) | [Read guide](contact-sensing-and-manipulation/asfinger/rebot-twin.md) |
| asMagicKnife System · Handheld | Visual reference | `scene_handheld.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicknife-handheld) | [Read guide](contact-sensing-and-manipulation/asmagicknife/handheld.md) |
| asMagicKnife System · Robot-arm mounted | Visual reference | `scene_arm_visual.xml` | [Open in Studio](https://asimplemagic.com/?sample=asmagicknife-robot-arm-mounted) | [Read guide](contact-sensing-and-manipulation/asmagicknife/robot-arm-mounted.md) |

### Quadrupeds

| Configuration | Supported use | Entry scene | Studio | Guide |
| --- | --- | --- | --- | --- |
| asOverDog · Bennett | Published policy | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett) | [Read guide](locomotion-and-balance/asoverdog/#asoverdog-bennett) |
| asOverDog · Planar | Published policy | `scene_planar.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar) | [Read guide](locomotion-and-balance/asoverdog/#asoverdog-planar) |
| asOverDog · Spherical | Published policy | `scene_spherical.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical) | [Read guide](locomotion-and-balance/asoverdog/#asoverdog-spherical) |
| asOverDog · Bennett leg mechanism | Interactive controls | `legs/bennett.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett-leg) | [Read guide](locomotion-and-balance/asoverdog/bennett-leg.md) |
| asOverDog · Planar leg mechanism | Interactive controls | `legs/planar.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar-leg) | [Read guide](locomotion-and-balance/asoverdog/planar-leg.md) |
| asOverDog · Spherical leg mechanism | Interactive controls | `legs/spherical.xml` | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical-leg) | [Read guide](locomotion-and-balance/asoverdog/spherical-leg.md) |
| ASimpleDog Series · Side-mounted | Visual reference | `scene_s_c0.xml` | [Open in Studio](https://asimplemagic.com/?sample=asimpledog-side-mounted) | [Read guide](locomotion-and-balance/asimpledog/side-mounted.md) |
| ASimpleDog Series · Front-mounted | Visual reference | `scene_f_c0.xml` | [Open in Studio](https://asimplemagic.com/?sample=asimpledog-front-mounted) | [Read guide](locomotion-and-balance/asimpledog/front-mounted.md) |
| ASimpleDog Series · Side-mounted leg | Interactive controls | `legs/side-mounted.xml` | [Open in Studio](https://asimplemagic.com/?sample=asimpledog-side-leg) | [Read guide](locomotion-and-balance/asimpledog/side-mounted-leg.md) |
| ASimpleDog Series · Front-mounted leg | Interactive controls | `legs/front-mounted.xml` | [Open in Studio](https://asimplemagic.com/?sample=asimpledog-front-leg) | [Read guide](locomotion-and-balance/asimpledog/front-mounted-leg.md) |

### Humanoids

| Configuration | Supported use | Entry scene | Studio | Guide |
| --- | --- | --- | --- | --- |
| asRoBallet · Floating-ball balance | Published policy | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asroballet) | [Read guide](locomotion-and-balance/asroballet/) |
| asRoBallet · Ball-joint variant | Interactive controls | `scene_ball_joint.xml` | [Open in Studio](https://asimplemagic.com/?sample=asroballet-ball-joint) | [Read guide](locomotion-and-balance/asroballet/ball-joint.md) |
| asRoBallet · BallBot base with ballast | Published policy | `ballbot/scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asroballet-ballbot) | [Read guide](locomotion-and-balance/asroballet/ballbot-base.md) |
| asRoBallet · Humanoid upper body on a fixed stand | Interactive controls | `upper_body/scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=asroballet-upper-body) | [Read guide](locomotion-and-balance/asroballet/upper-body.md) |
| LimX Oli · Closed-loop dynamics | Interactive controls | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=limx-oli) | [Read guide](reference/mujoco-menagerie.md#limx-oli) |
| LimX Oli · Serial visualization | Visual reference | `scene_serial.xml` | [Open in Studio](https://asimplemagic.com/?sample=limx-oli-serial) | [Read guide](reference/mujoco-menagerie.md#limx-oli) |
| LimX Luna · Closed-loop dynamics | Interactive controls | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=limx-luna) | [Read guide](reference/mujoco-menagerie.md#limx-luna) |
| LimX Luna · Serial visualization | Visual reference | `scene_serial.xml` | [Open in Studio](https://asimplemagic.com/?sample=limx-luna-serial) | [Read guide](reference/mujoco-menagerie.md#limx-luna) |
| LimX TRON 2B DASF · Whole-body humanoid | Interactive controls | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=limx-tron2-dasf) | [Read guide](reference/mujoco-menagerie.md#limx-tron-2b-dasf) |

### Bipeds

| Configuration | Supported use | Entry scene | Studio | Guide |
| --- | --- | --- | --- | --- |
| LimX TRON 1 · Point-foot | Interactive controls | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=limx-tron1) | [Read guide](reference/mujoco-menagerie.md#limx-tron-1) |
| LimX TRON 1 · Sole-foot | Interactive controls | `scene_sole.xml` | [Open in Studio](https://asimplemagic.com/?sample=limx-tron1-sole) | [Read guide](reference/mujoco-menagerie.md#limx-tron-1) |
| LimX TRON 1 · Wheel-foot | Interactive controls | `scene_wheel.xml` | [Open in Studio](https://asimplemagic.com/?sample=limx-tron1-wheel) | [Read guide](reference/mujoco-menagerie.md#limx-tron-1) |

### Manipulators

| Configuration | Supported use | Entry scene | Studio | Guide |
| --- | --- | --- | --- | --- |
| LimX TRON 2B DACH · Fixed-stand dual arms | Interactive controls | `scene.xml` | [Open in Studio](https://asimplemagic.com/?sample=limx-tron2-dach) | [Read guide](reference/mujoco-menagerie.md#limx-tron-2b-dach) |
| LimX TRON 2B DACH · Fixed-stand dual arms with graspers | Interactive controls | `scene_grasper.xml` | [Open in Studio](https://asimplemagic.com/?sample=limx-tron2-dach-grasper) | [Read guide](reference/mujoco-menagerie.md#limx-tron-2b-dach) |

These tables are generated from the shared asMenagerie catalog.
[View studio-samples.json at bf21fa7](https://github.com/ASimpleMagic/asMenagerie/blob/bf21fa7a05331fac7625a6b983e1f0d71a03fe2c/studio-samples.json)

## Run the research models

In Studio, choose **asMenagerie** for the lab's research models or **MuJoCo Menagerie** for models from the fork, including LimX. [Guide to the Menagerie fork](reference/mujoco-menagerie.md)

In a desktop browser, choose **Open in Studio** to load the matching scene as a guest. The main editor’s MuJoCo Live 4.0.1 WebAssembly simulator opens paused. For asRoBallet and asOverDog, click **Run policy** below **Entry model** to start the published ONNX policy.

## Browse and preview the catalogs

Browse the ASimpleMagic model packages and the combined DeepMind catalog on GitHub. Each ASimpleMagic model links to its guide, its MuJoCo Live scene, and its **Open in Studio** configuration.

| GitHub collection                                                                          | Contents                                                                             |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| [asMenagerie research models](https://github.com/ASimpleMagic/asMenagerie)                 | ASimpleMagic scenes, model sources, licenses, and Studio archives.                   |
| [ASimpleMagic MuJoCo Menagerie](reference/mujoco-menagerie.md)                             | The Menagerie fork and ready-to-import LimX models for teaching and simulation.       |
| [Full catalog preview](https://github.com/ASimpleMagic/asMenagerie/tree/full-catalog)      | The pinned DeepMind Menagerie catalog and the ASimpleMagic packages in one checkout. |
| [DeepMind Menagerie](https://github.com/google-deepmind/mujoco_menagerie#menagerie-models) | The upstream catalog and development.                                                |

## Open a Menagerie model folder

1. Clone or download the catalog repository and locate the robot’s folder. Read its README for the scene file and any additional dependencies. Keep the included XML and assets in their original relative paths.
2. In Studio, click **Open folder** and select the complete model folder. Grant read access when prompted.
3. In **Entry model**, select the scene named in the model README, often `scene.xml`. Click **Apply** to load it in the simulator.

If your browser cannot grant folder access, ZIP the contents of the model folder and use **Import ZIP**. [Projects and saving](https://docs.asimplemagic.com/studio-workflows/projects)
