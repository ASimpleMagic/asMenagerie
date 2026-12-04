---
description: Open models from the ASimpleMagic MuJoCo Menagerie fork in Studio, including LimX Dynamics robots.
---

# ASimpleMagic MuJoCo Menagerie

In ASimpleMagic Studio, click **MuJoCo Menagerie**, choose a model from the fork's gallery, then click **Open model**. Use **asMenagerie** for the lab's research models. [Open Studio](https://asimplemagic.com/)

The fork includes Google DeepMind's model library and ASimpleMagic additions. Each model folder provides the MJCF scenes, assets, documentation, and license. If a model reaches a browser compatibility limit, open its source package and run the scene in desktop MuJoCo. [Browse the full fork](https://github.com/ASimpleMagic/mujoco_menagerie) · [Open a Menagerie model folder in Studio](../#open-a-menagerie-model-folder)

## LimX Dynamics models

Find LimX configurations under **MuJoCo Menagerie** or use their direct links in the configuration table. For offline use, download a Studio ZIP below and choose **Open → Import ZIP**. Use **Entry model** and **Apply** to switch between scenes in the same project. The projects support model inspection and passive simulation. Dynamic scenes also expose manual actuator controls. [Studio configuration links](../#studio-configurations)

### LimX Oli

Compare the floating-base `HU_D04_01` with its serial visualization model. The full scene models parallel ankle and waist linkages through six equality constraints and includes 31 torque actuators and an IMU. Inspect the effect of modeling these mechanisms explicitly.

[Source package](https://github.com/ASimpleMagic/mujoco_menagerie/tree/f9c5a3e629d31c9db8a745674d1478fd13aa7c3b/limx_oli) · [Download Studio ZIP](https://raw.githubusercontent.com/ASimpleMagic/asMenagerie/f1be05026e147121a5dd0a752fbf9aba257f2cd1/assets/limx-oli-studio.zip)

### LimX TRON 1

Compare point feet, articulated sole feet, and powered wheels on the same biped. Inspect differences in the contact geometry and actuator sets, then compare what happens under the same initial pose and terrain. LimX’s browser demo provides a separate reference for locomotion with a policy.

[Source package](https://github.com/ASimpleMagic/mujoco_menagerie/tree/f9c5a3e629d31c9db8a745674d1478fd13aa7c3b/limx_tron1) · [Download Studio ZIP](https://raw.githubusercontent.com/ASimpleMagic/asMenagerie/f1be05026e147121a5dd0a752fbf9aba257f2cd1/assets/limx-tron1-studio.zip) · [LimX browser demo](https://huggingface.co/spaces/limxdynamics/tron1-teleop)

### LimX Luna

Compare 27-actuator closed-loop dynamics with a serial model suited to pose inspection and retargeting. LimX provides an example trajectory for a motion-tracking lab.

[Source package](https://github.com/ASimpleMagic/mujoco_menagerie/tree/f9c5a3e629d31c9db8a745674d1478fd13aa7c3b/limx_luna) · [Download Studio ZIP](https://raw.githubusercontent.com/ASimpleMagic/asMenagerie/a68a0ac7b32e9e381c6150dce824fd121f4ebc32/assets/limx-luna-studio.zip) · [LimX motion example](https://github.com/limxdynamics/luna-beyondmimic/blob/main/motions/README.md)

### LimX TRON 2B DACH

Use the fixed-stand dual-arm model to study coordinated reaches and task-space control. Compare the base and grasper configurations.

[Source package](https://github.com/ASimpleMagic/mujoco_menagerie/tree/f9c5a3e629d31c9db8a745674d1478fd13aa7c3b/limx_tron2_dach) · [Download Studio ZIP](https://raw.githubusercontent.com/ASimpleMagic/asMenagerie/a68a0ac7b32e9e381c6150dce824fd121f4ebc32/assets/limx-tron2-dach-studio.zip)

### LimX TRON 2B DASF

Add a floating base and legs to the dual-arm system. Compare the fixed-stand and whole-body models to identify the extra balance and contact considerations that enter a reaching task.

[Source package](https://github.com/ASimpleMagic/mujoco_menagerie/tree/f9c5a3e629d31c9db8a745674d1478fd13aa7c3b/limx_tron2_dasf) · [Download Studio ZIP](https://raw.githubusercontent.com/ASimpleMagic/asMenagerie/a68a0ac7b32e9e381c6150dce824fd121f4ebc32/assets/limx-tron2-dasf-studio.zip)

The Luna and TRON 2 Studio ZIPs set a 64 MiB MuJoCo simulation memory arena for browser use. The pinned source packages retain the original model settings.

## Reuse and citation

Each LimX package records the upstream revision, model adaptations, and license. Cite the pinned source package used in the experiment and preserve its license and notices when redistributing the files.
