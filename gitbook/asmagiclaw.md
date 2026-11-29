---
description: Compare the mounted and handheld asMagiClaw grippers in Studio.
---

# asMagiClaw

asMagiClaw uses the same two-finger gripper for handheld demonstrations and robot-mounted manipulation. Wu et al. combine sensing from cameras inside the soft polyhedral fingers with pose and scene measurements from an iPhone. Changing the mount preserves the gripper and sensor placement during the move from a person's hand to a robot arm. [MagiClaw paper](https://arxiv.org/abs/2509.19169) · [asProSoRo soft sensing](asprosoro.md)

In Studio, start with the fixed end-effector to inspect the four-bar jaw motion. Then move the handheld assembly and watch the rear camera move with it. The simulations use a rigid contact approximation at the fingertips.

## Choose a configuration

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

### asMagiClaw End-effector

The workbench fixes the flange in place. Open and close the jaws, then inspect the same motion from the phone camera. [End-effector example](asmagiclaw/end-effector.md) · [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw)

### asMagiClaw Handheld

The UMI-style workbench adds the handle, trigger, and six-axis pose controls. Lift the assembly and watch the camera move with it. [Handheld example](asmagiclaw/handheld.md) · [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw-handheld)

## Sources and citation

Cite the MagiClaw paper for the gripper design and its handheld and robot-mounted use. The workbench uses the pinned MJCF package with its BSD 3-Clause license notice. [MagiClaw paper](https://arxiv.org/abs/2509.19169) · [Model package](https://github.com/ASimpleMagic/asMenagerie/tree/main/asmagiclaw) · [MJCF, validation, and license](https://github.com/ASimpleMagic/mujoco_menagerie/tree/67679147a8640d1035dfcd57d0628b17021111d1/asmagiclaw) · [Original model assets](https://github.com/asMagiClaw/magiclaw-model/tree/c71dbb9a5ab853d32190a52089064dc31c647f65)
