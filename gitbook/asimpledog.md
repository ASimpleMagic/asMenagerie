---
description: Compare the side-mounted and front-mounted ASimpleDog quadruped assemblies across sixteen nominal stances.
---

# ASimpleDog Series

ASimpleDog studies how limb twist and the order of the hip joints affect quadruped locomotion. The side-mounted and front-mounted assemblies each have eight hip-rotation arrangements. The Studio scenes display the public atlas geometry in fixed nominal evaluation stances. [Project atlas](https://asimpledog.pages.dev/#configurations) · [Lab research summary](https://ancorasir.com/wei2027asimpledogexploring/)

![ASimpleDog limb configurations and examples of the locomotion evaluation terrains](assets/showcase/asimpledog.webp)

## Choose an assembly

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
      <td><h3>Side-mounted</h3></td>
      <td><figure><img src="assets/showcase/asimpledog-side-mounted.webp" alt="Camera orbit around the side-mounted ASimpleDog assembly in its C0 stance"/></figure></td>
      <td>Hip flexion, then hip abduction. <a href="https://asimplemagic.com/?sample=asimpledog-side-mounted">Open in Studio</a></td>
      <td><a href="asimpledog/side-mounted.md">Side-mounted guide</a></td>
    </tr>
    <tr>
      <td><h3>Front-mounted</h3></td>
      <td><figure><img src="assets/showcase/asimpledog-front-mounted.webp" alt="Camera orbit around the front-mounted ASimpleDog assembly in its C0 stance"/></figure></td>
      <td>Hip abduction, then hip flexion. <a href="https://asimplemagic.com/?sample=asimpledog-front-mounted">Open in Studio</a></td>
      <td><a href="asimpledog/front-mounted.md">Front-mounted guide</a></td>
    </tr>
  </tbody>
</table>

Both links open the C0 arrangement. Compare that pair first, then select the same suffix in both assemblies to see how a different hip-rotation arrangement changes the stance. Use **Entry model** to select the scene and **Apply** to load it into the main simulator.

## Read the locomotion study

During the original simulations, hip rotation was fixed and the other three joints on each leg were controlled. The study compared learned locomotion policies across terrain and velocity conditions. The physical measurements came from an RS06 actuator bench and were used for actuator identification and validation. The lab lists the manuscript as an ICRA 2027 submission under review. [Lab manuscript and video](https://ancorasir.com/wei2027asimpledogexploring/) · [Evaluation explorer](https://asimpledog.pages.dev/evaluation/) · [Actuator bench records](https://asimpledog.pages.dev/#calibration)
