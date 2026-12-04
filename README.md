# asMenagerie

Research robot models and workspaces from ASimpleMagic for MuJoCo and ASimpleMagic Studio.

[ASimpleMagic Docs](https://docs.asimplemagic.com/asmenagerie/) · [Studio](https://asimplemagic.com/) · [Full catalog](https://github.com/ASimpleMagic/asMenagerie/tree/full-catalog) · [Catalog preview release](https://github.com/ASimpleMagic/asMenagerie/releases/tag/v0.1.0-preview.2)

## Research models

<!-- BEGIN STUDIO CATALOG -->

| System · Configuration | Supported use | MJCF | MuJoCo Live | Studio | Docs |
| --- | --- | --- | --- | --- | --- |
| [asRoBallet · Floating-ball balance](asroballet/) | Published policy | [scene.xml](asroballet/scene.xml) | [Floating ball](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asroballet/scene.xml) | [Open in Studio](https://asimplemagic.com/?sample=asroballet) | [Guide](https://docs.asimplemagic.com/asmenagerie/asroballet/) |
| asRoBallet · Ball-joint variant | Interactive controls | [scene_ball_joint.xml](asroballet/scene_ball_joint.xml) | [Ball joint](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asroballet/scene_ball_joint.xml) | [Open in Studio](https://asimplemagic.com/?sample=asroballet-ball-joint) | [Guide](https://docs.asimplemagic.com/asmenagerie/asroballet/ball-joint) |
| asRoBallet · BallBot base with ballast | Published policy | [ballbot/scene.xml](asroballet/ballbot/scene.xml) | [BallBot base](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asroballet/ballbot/scene.xml) | [Open in Studio](https://asimplemagic.com/?sample=asroballet-ballbot) | [Guide](https://docs.asimplemagic.com/asmenagerie/locomotion-and-balance/asroballet/ballbot-base) |
| asRoBallet · Humanoid upper body on a fixed stand | Interactive controls | [upper_body/scene.xml](asroballet/upper_body/scene.xml) | [Upper body](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asroballet/upper_body/scene.xml) | [Open in Studio](https://asimplemagic.com/?sample=asroballet-upper-body) | [Guide](https://docs.asimplemagic.com/asmenagerie/locomotion-and-balance/asroballet/upper-body) |
| [asOverDog · Bennett](asoverdog/) | Published policy | [scene.xml](asoverdog/scene.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asoverdog/scene.xml) | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett) | [Guide](https://docs.asimplemagic.com/asmenagerie/asoverdog/#asoverdog-bennett) |
| asOverDog · Planar | Published policy | [scene_planar.xml](asoverdog/scene_planar.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asoverdog/scene_planar.xml) | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar) | [Guide](https://docs.asimplemagic.com/asmenagerie/asoverdog/#asoverdog-planar) |
| asOverDog · Spherical | Published policy | [scene_spherical.xml](asoverdog/scene_spherical.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asoverdog/scene_spherical.xml) | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical) | [Guide](https://docs.asimplemagic.com/asmenagerie/asoverdog/#asoverdog-spherical) |
| asOverDog · Bennett leg mechanism | Interactive controls | [legs/bennett.xml](asoverdog/legs/bennett.xml) | [Bennett leg](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asoverdog/legs/bennett.xml) | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-bennett-leg) | [Guide](https://docs.asimplemagic.com/asmenagerie/locomotion-and-balance/asoverdog/bennett-leg) |
| asOverDog · Planar leg mechanism | Interactive controls | [legs/planar.xml](asoverdog/legs/planar.xml) | [Planar leg](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asoverdog/legs/planar.xml) | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-planar-leg) | [Guide](https://docs.asimplemagic.com/asmenagerie/locomotion-and-balance/asoverdog/planar-leg) |
| asOverDog · Spherical leg mechanism | Interactive controls | [legs/spherical.xml](asoverdog/legs/spherical.xml) | [Spherical leg](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asoverdog/legs/spherical.xml) | [Open in Studio](https://asimplemagic.com/?sample=asoverdog-spherical-leg) | [Guide](https://docs.asimplemagic.com/asmenagerie/locomotion-and-balance/asoverdog/spherical-leg) |
| [ASimpleDog Series · Side-mounted](asimpledog/) | Visual reference | [scene_s_c0.xml](asimpledog/scene_s_c0.xml) | [Visual preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asimpledog/scene_s_c0.xml) | [Open in Studio](https://asimplemagic.com/?sample=asimpledog-side-mounted) | [Guide](https://docs.asimplemagic.com/asmenagerie/asimpledog/side-mounted) |
| ASimpleDog Series · Front-mounted | Visual reference | [scene_f_c0.xml](asimpledog/scene_f_c0.xml) | [Visual preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asimpledog/scene_f_c0.xml) | [Open in Studio](https://asimplemagic.com/?sample=asimpledog-front-mounted) | [Guide](https://docs.asimplemagic.com/asmenagerie/asimpledog/front-mounted) |
| [asMagiClaw · End-effector](asmagiclaw/) | Interactive controls | [scene.xml](asmagiclaw/scene.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asmagiclaw/scene.xml) | [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw) | [Guide](https://docs.asimplemagic.com/asmenagerie/asmagiclaw/) |
| asMagiClaw · Handheld | Interactive controls | [scene_handheld_umi.xml](asmagiclaw/scene_handheld_umi.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asmagiclaw/scene_handheld_umi.xml) | [Open in Studio](https://asimplemagic.com/?sample=asmagiclaw-handheld) | [Guide](https://docs.asimplemagic.com/asmenagerie/asmagiclaw/) |
| [asFinger · Round pusher](asfinger/) | Interactive controls | [scene_round_pusher.xml](asfinger/scene_round_pusher.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asfinger/scene_round_pusher.xml) | [Open in Studio](https://asimplemagic.com/?sample=asfinger-round-pusher) | [Guide](https://docs.asimplemagic.com/asmenagerie/asfinger/round-pusher) |
| asFinger · Square pusher | Interactive controls | [scene_square_pusher.xml](asfinger/scene_square_pusher.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asfinger/scene_square_pusher.xml) | [Open in Studio](https://asimplemagic.com/?sample=asfinger-square-pusher) | [Guide](https://docs.asimplemagic.com/asmenagerie/asfinger/square-pusher) |
| asFinger · Pad pusher | Interactive controls | [scene_pad_pusher.xml](asfinger/scene_pad_pusher.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asfinger/scene_pad_pusher.xml) | [Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-pusher) | [Guide](https://docs.asimplemagic.com/asmenagerie/asfinger/pad-pusher) |
| asFinger · Pad pusher with TPU tip | Interactive controls | [scene_pad_tpu.xml](asfinger/scene_pad_tpu.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asfinger/scene_pad_tpu.xml) | [Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-tpu) | [Guide](https://docs.asimplemagic.com/asmenagerie/asfinger/pad-tpu) |
| asFinger · Pad pusher with TPU tip and e-skin pocket | Interactive controls | [scene_pad_tactile.xml](asfinger/scene_pad_tactile.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asfinger/scene_pad_tactile.xml) | [Open in Studio](https://asimplemagic.com/?sample=asfinger-pad-tactile) | [Guide](https://docs.asimplemagic.com/asmenagerie/asfinger/pad-tactile) |
| asFinger · Round pusher with reBot RS flange | Interactive controls | [scene_rebot_rs_flange.xml](asfinger/scene_rebot_rs_flange.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asfinger/scene_rebot_rs_flange.xml) | [Open in Studio](https://asimplemagic.com/?sample=asfinger-rebot-rs-flange) | [Guide](https://docs.asimplemagic.com/asmenagerie/asfinger/rebot-rs-flange) |
| asFinger · reBot B601-RS simulation twin | Interactive controls | [twin/scene_rebot_twin.xml](asfinger/twin/scene_rebot_twin.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asfinger/twin/scene_rebot_twin.xml) | [Open in Studio](https://asimplemagic.com/?sample=asfinger-rebot-twin) | [Guide](https://docs.asimplemagic.com/asmenagerie/asfinger/rebot-twin) |
| [asMagicKnife System · Handheld](asmagicknife/) | Visual reference | [scene_handheld.xml](asmagicknife/scene_handheld.xml) | [Visual preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asmagicknife/scene_handheld.xml) | [Open in Studio](https://asimplemagic.com/?sample=asmagicknife-handheld) | [Guide](https://docs.asimplemagic.com/asmenagerie/asmagicknife/handheld) |
| asMagicKnife System · Robot-arm mounted | Visual reference | [scene_arm_visual.xml](asmagicknife/scene_arm_visual.xml) | [Visual preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asmagicknife/scene_arm_visual.xml) | [Open in Studio](https://asimplemagic.com/?sample=asmagicknife-robot-arm-mounted) | [Guide](https://docs.asimplemagic.com/asmenagerie/asmagicknife/robot-arm-mounted) |
| [asProSoRo · Cylinder](asprosoro/) | Interactive controls | [scene_cylinder.xml](asprosoro/scene_cylinder.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asprosoro/scene_cylinder.xml) | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-cylinder) | [Guide](https://docs.asimplemagic.com/asmenagerie/asprosoro/cylinder) |
| asProSoRo · Octagonal prism | Interactive controls | [scene_octagonal_prism.xml](asprosoro/scene_octagonal_prism.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asprosoro/scene_octagonal_prism.xml) | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-octagonal-prism) | [Guide](https://docs.asimplemagic.com/asmenagerie/asprosoro/octagonal-prism) |
| asProSoRo · Quadrangular prism | Interactive controls | [scene_quadrangular_prism.xml](asprosoro/scene_quadrangular_prism.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asprosoro/scene_quadrangular_prism.xml) | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-quadrangular-prism) | [Guide](https://docs.asimplemagic.com/asmenagerie/asprosoro/quadrangular-prism) |
| asProSoRo · Origami | Interactive controls | [scene_origami.xml](asprosoro/scene_origami.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asprosoro/scene_origami.xml) | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-origami) | [Guide](https://docs.asimplemagic.com/asmenagerie/asprosoro/origami) |
| asProSoRo · Dome | Interactive controls | [scene_dome.xml](asprosoro/scene_dome.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asprosoro/scene_dome.xml) | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-dome) | [Guide](https://docs.asimplemagic.com/asmenagerie/asprosoro/dome) |
| asProSoRo · Original Omni-neck | Interactive controls | [scene_omnineck_original_hardware.xml](asprosoro/scene_omnineck_original_hardware.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asprosoro/scene_omnineck_original_hardware.xml) | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck-original-hardware) | [Guide](https://docs.asimplemagic.com/asmenagerie/asprosoro/omnineck-original-hardware) |
| asProSoRo · OmniNeck | Interactive controls | [scene_omnineck.xml](asprosoro/scene_omnineck.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asprosoro/scene_omnineck.xml) | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-omnineck) | [Guide](https://docs.asimplemagic.com/asmenagerie/asprosoro/omnineck) |
| asProSoRo · MetaFinger | Interactive controls | [scene_metafinger.xml](asprosoro/scene_metafinger.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asprosoro/scene_metafinger.xml) | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger) | [Guide](https://docs.asimplemagic.com/asmenagerie/asprosoro/metafinger) |
| asProSoRo · MetaFinger Surf | Interactive controls | [scene_metafinger_surf.xml](asprosoro/scene_metafinger_surf.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asprosoro/scene_metafinger_surf.xml) | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metafinger-surf) | [Guide](https://docs.asimplemagic.com/asmenagerie/asprosoro/metafinger-surf) |
| asProSoRo · MetaBall | Interactive controls | [scene_metaball.xml](asprosoro/scene_metaball.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asprosoro/scene_metaball.xml) | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball) | [Guide](https://docs.asimplemagic.com/asmenagerie/asprosoro/metaball) |
| asProSoRo · MetaBall coarsened mesh | Interactive controls | [scene_metaball_coarsened.xml](asprosoro/scene_metaball_coarsened.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asprosoro/scene_metaball_coarsened.xml) | [Open in Studio](https://asimplemagic.com/?sample=asprosoro-metaball-coarsened) | [Guide](https://docs.asimplemagic.com/asmenagerie/asprosoro/metaball-coarsened) |
| [asMagicBrain Platform · Platform only](asmagicbrain_platform/) | Visual reference | [scene.xml](asmagicbrain_platform/scene.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asmagicbrain_platform/scene.xml) | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-platform) | [Guide](https://docs.asimplemagic.com/asmenagerie/asmagicbrain-platform/) |
| asMagicBrain Platform · reBot arm | Interactive controls | [scene_rebot.xml](asmagicbrain_platform/scene_rebot.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asmagicbrain_platform/scene_rebot.xml) | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot) | [Guide](https://docs.asimplemagic.com/asmenagerie/asmagicbrain-platform/) |
| asMagicBrain Platform · Standalone LEAP Hand | Interactive controls | [scene_leap.xml](asmagicbrain_platform/scene_leap.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asmagicbrain_platform/scene_leap.xml) | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-leap) | [Guide](https://docs.asimplemagic.com/asmenagerie/asmagicbrain-platform/) |
| asMagicBrain Platform · reBot arm with wrist-mounted LEAP Hand | Interactive controls | [scene_rebot_leap.xml](asmagicbrain_platform/scene_rebot_leap.xml) | [Preview](https://live.mujoco.org/?model=github:ASimpleMagic/asMenagerie/main/asmagicbrain_platform/scene_rebot_leap.xml) | [Open in Studio](https://asimplemagic.com/?sample=asmagicbrain-rebot-leap) | [Guide](https://docs.asimplemagic.com/asmenagerie/asmagicbrain-platform/) |

<!-- END STUDIO CATALOG -->

Studio opens these links in the main editor and simulator. For asRoBallet and asOverDog, use **Run policy** to start the published controller. The [Studio catalog](studio-samples.json) supplies the names, launch URLs, archives, and entry scenes for Studio, Docs, and this table.

## Repository layout

| Location | Contents |
| --- | --- |
| [`main`](https://github.com/ASimpleMagic/asMenagerie/tree/main) | ASimpleMagic’s model packages, Studio archives, research material, and the pinned upstream revision. This is where model changes are developed. |
| [`full-catalog`](https://github.com/ASimpleMagic/asMenagerie/tree/full-catalog) | The complete [DeepMind Menagerie `v2026.11.4`](https://github.com/google-deepmind/mujoco_menagerie/tree/v2026.11.4) tree and its Git history, plus the ASimpleMagic packages. |
| [Existing Menagerie fork](https://github.com/ASimpleMagic/mujoco_menagerie) | The GitHub fork for upstream contributions and published links. |

The [preview release](https://github.com/ASimpleMagic/asMenagerie/releases/tag/v0.1.0-preview.2) pins the combined source tree. Model directories carry their own source credits and licenses. The catalog uses Menagerie’s MJCF folder layout and license aggregation.

## Update the Studio catalog

Add or rename configurations in [`studio-samples.json`](studio-samples.json). Keep existing sample IDs and URLs when renaming a configuration. Pin each Studio ZIP to the commit that contains it.

On the computer with the Studio and Docs checkouts, prepare both builds with one command.

```sh
python3 scripts/prepare_catalog_release.py \
  --studio-source ../ASimpleMagic-Studio-Web \
  --docs-source ../Docs \
  --output ../asmenagerie-release
```

Use Node.js 22 or newer and install the Docs dependencies with `pnpm install --frozen-lockfile`. Supply the controller-enabled MuJoCo JS/WASM folder with `--controller-runtime` if the Studio checkout has no `editor/.cache/mujoco-controller-4.0.1` copy. The runner uses the normal Studio build and accepts `--node` and vendor archive overrides.

The command regenerates the README, commits the catalog and table together locally, and builds both sites from that catalog commit. It compares the previous public URLs, checks the rendered Docs and README, and opens each launch through Studio's actual loader with the pinned ZIP. Successful runs produce the hosting bundles and `verified-release.json`. Use the staged Studio release URL in the built-in browser to check the simulator before promoting the Studio homepage and publishing Docs.

GitHub checks the generated table and protects existing Studio URLs on pushes and pull requests. Run `python3 scripts/render_studio_catalog.py` to regenerate just the README.

## Build the full catalog

Use Git and [uv](https://docs.astral.sh/uv/). Create a fresh checkout of the upstream revision recorded in [`upstream.lock`](upstream.lock), then run the assembler from this repository.

```sh
git clone --branch v2026.11.4 --single-branch https://github.com/google-deepmind/mujoco_menagerie.git menagerie-full
uv run --no-project scripts/assemble_full_catalog.py menagerie-full
```

The assembler adds the ASimpleMagic files, registers their default scenes, and regenerates the combined license. The original upstream model directories and gallery remain available in the resulting checkout.
