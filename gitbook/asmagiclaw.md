---
description: Compare the mounted and handheld asMagiClaw grippers in Studio.
---

# asMagiClaw

asMagiClaw uses the same two-finger gripper for handheld demonstrations and robot-mounted manipulation. Wu et al. combine sensing from cameras inside the soft polyhedral fingers with pose and scene measurements from an iPhone. Changing the mount preserves the gripper and sensor placement during the move from a person's hand to a robot arm. [MagiClaw paper](https://arxiv.org/abs/2509.19169) · [asProSoRo soft sensing](asprosoro.md)

In Studio, start with the fixed end-effector to inspect the four-bar jaw motion. Then move the handheld assembly and watch the rear camera move with it. The simulations use a rigid contact approximation at the fingertips.

## Choose a configuration

Select a card to open its guide.

<table data-view="cards" data-card-size="medium">
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th></th>
      <th data-hidden data-card-target data-type="content-ref"></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><h3>asMagiClaw End-effector</h3></td>
      <td><figure><img src="assets/showcase/asmagiclaw-end-effector.webp" alt="The flange-mounted asMagiClaw opening and closing its jaws in Studio"/></figure></td>
      <td>The workbench fixes the flange in place. Open and close the jaws, then inspect the same motion from the phone camera. <a href="https://asimplemagic.com/?sample=asmagiclaw">Open in Studio</a></td>
      <td><a href="asmagiclaw/end-effector.md">End-effector example</a></td>
    </tr>
    <tr>
      <td><h3>asMagiClaw Handheld</h3></td>
      <td><figure><img src="assets/showcase/asmagiclaw-handheld.webp" alt="The handheld asMagiClaw with its handle and camera moving in Studio"/></figure></td>
      <td>The UMI-style workbench adds the handle, trigger, and six-axis pose controls. Lift the assembly and watch the camera move with it. <a href="https://asimplemagic.com/?sample=asmagiclaw-handheld">Open in Studio</a></td>
      <td><a href="asmagiclaw/handheld.md">Handheld example</a></td>
    </tr>
  </tbody>
</table>

## Sources and citation

Cite the MagiClaw paper for the gripper design and its handheld and robot-mounted use. The workbench uses the pinned MJCF package with its BSD 3-Clause license notice. [MagiClaw paper](https://arxiv.org/abs/2509.19169) · [Model package](https://github.com/ASimpleMagic/asMenagerie/tree/main/asmagiclaw) · [MJCF, validation, and license](https://github.com/ASimpleMagic/mujoco_menagerie/tree/67679147a8640d1035dfcd57d0628b17021111d1/asmagiclaw) · [Original model assets](https://github.com/asMagiClaw/magiclaw-model/tree/c71dbb9a5ab853d32190a52089064dc31c647f65)
