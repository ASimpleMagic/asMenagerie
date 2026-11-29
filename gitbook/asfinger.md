---
description: Compare six asFinger pushers and explore the arm-mounted reBot twin in Studio.
---

# asFinger

asFinger uses a phone as the wrist camera on a parametric pushing tool. Compare six standalone tool designs in the Studio workbench, then open the arm-mounted twin to see how the as-built round pusher and wrist camera move with the reBot B601-RS. The upstream project reports using the round iPhone 17 Pro tool on a physical reBot Arm RS. [asFinger project](https://github.com/asEmbodiedAISyst/asFinger) · [Original asFinger editor](https://asembodiedaisyst.github.io/asFinger/editor/)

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
      <td><h3>Round pusher</h3></td>
      <td><figure><img src="assets/showcase/asfinger-round-pusher.webp" alt="Studio view of the round rod and hemispherical tip aligned with the workbench block"/></figure></td>
      <td>Start with the 15 mm round rod and hemispherical tip. <a href="https://asimplemagic.com/?sample=asfinger-round-pusher">Open in Studio</a></td>
      <td><a href="asfinger/round-pusher.md">Round pusher guide</a></td>
    </tr>
    <tr>
      <td><h3>Square pusher</h3></td>
      <td><figure><img src="assets/showcase/asfinger-square-pusher.webp" alt="Studio view of the square rod with its flat end facing the workbench block"/></figure></td>
      <td>See how a 10 mm square rod presents its flat end to the block. <a href="https://asimplemagic.com/?sample=asfinger-square-pusher">Open in Studio</a></td>
      <td><a href="asfinger/square-pusher.md">Square pusher guide</a></td>
    </tr>
    <tr>
      <td><h3>Pad pusher</h3></td>
      <td><figure><img src="assets/showcase/asfinger-pad-pusher.webp" alt="Studio view of the one-piece pusher with a curved pad at the end of the square bar"/></figure></td>
      <td>Inspect the curved pad on a one-piece 22 mm square bar. <a href="https://asimplemagic.com/?sample=asfinger-pad-pusher">Open in Studio</a></td>
      <td><a href="asfinger/pad-pusher.md">Pad pusher guide</a></td>
    </tr>
    <tr>
      <td><h3>Pad pusher with TPU tip</h3></td>
      <td><figure><img src="assets/showcase/asfinger-pad-tpu.webp" alt="Studio view of the pad pusher with a separate TPU tip mounted to the tool body"/></figure></td>
      <td>Inspect the separately printable tip and its interface with the body. <a href="https://asimplemagic.com/?sample=asfinger-pad-tpu">Open in Studio</a></td>
      <td><a href="asfinger/pad-tpu.md">Pad pusher with TPU tip guide</a></td>
    </tr>
    <tr>
      <td><h3>Pad pusher with TPU tip and e-skin pocket</h3></td>
      <td><figure><img src="assets/showcase/asfinger-pad-tactile.webp" alt="Studio view of the TPU pad pusher with a recess for the e-skin sensor"/></figure></td>
      <td>Locate the sensor recess and routing features in the geometry. <a href="https://asimplemagic.com/?sample=asfinger-pad-tactile">Open in Studio</a></td>
      <td><a href="asfinger/pad-tactile.md">Pad pusher with TPU tip and e-skin pocket guide</a></td>
    </tr>
    <tr>
      <td><h3>Round pusher with reBot RS flange</h3></td>
      <td><figure><img src="assets/showcase/asfinger-rebot-rs-flange.webp" alt="Studio view of the round pusher with the reBot RS flange at its mounting end"/></figure></td>
      <td>Inspect the round tool’s direct-mount plate for the reBot joint-6 rotor. <a href="https://asimplemagic.com/?sample=asfinger-rebot-rs-flange">Open in Studio</a></td>
      <td><a href="asfinger/rebot-rs-flange.md">Round pusher with reBot RS flange guide</a></td>
    </tr>
    <tr>
      <td><h3>reBot B601-RS simulation twin</h3></td>
      <td><figure><img src="assets/showcase/asfinger-rebot-twin.webp" alt="Studio camera orbit around the reBot arm and its phone-equipped round pusher"/></figure></td>
      <td>Move the mounted tool with six joint controls and compare the operator, overhead, and wrist views. <a href="https://asimplemagic.com/?sample=asfinger-rebot-twin">Open in Studio</a></td>
      <td><a href="asfinger/rebot-twin.md">reBot B601-RS simulation twin guide</a></td>
    </tr>
  </tbody>
</table>

## Run the workbench

1. Open one of the six standalone tools and select **Run** in Studio’s main simulator.
2. In **Inspector → Controls**, set `push_slide` to `0.06` to move the tool 60 mm toward the block. The control ranges from 0 to 0.065 m.
3. Use the camera selector to switch from the `workbench` view to `C_main`, `C_ultrawide`, or `C_tele`. Select **Reset** before trying another push.

The standalone scenes use a generated tool, approximate rigid-body collision geometry, and a synthetic slide fixture. The phone cameras use the fields of view and frames from the source design. The upstream generator estimates part masses from geometry and density, and its camera model uses field of view and resolution. [MuJoCo export documentation](https://asembodiedaisyst.github.io/asFinger/docs/user/mjcf/)

## Design and research tools

Open the original asFinger editor to change parameters and export printable geometry. The published Python twin documents camera registration, the calibrated arm controller, and the local data needed to replay recorded episodes. [Parametric editor](https://asembodiedaisyst.github.io/asFinger/editor/) · [Upstream simulation twin documentation](https://asembodiedaisyst.github.io/asFinger/docs/user/simulation-twin/)

The workbench models use the published presets and original asFinger assets from the MIT-licensed source. The upstream notices describe the separate licenses of the third-party arm previews and Seeed reBot meshes. [Pinned source](https://github.com/asEmbodiedAISyst/asFinger/tree/d905870be3da33f383374f25625d633f6f16fc4b) · [Upstream notices](https://github.com/asEmbodiedAISyst/asFinger/blob/d905870be3da33f383374f25625d633f6f16fc4b/NOTICE)
