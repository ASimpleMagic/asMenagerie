# asFinger

asFinger is a parametric pushing tool from the Design & Learning Research Group. These six Studio workbenches use the original iPhone 17 Pro configuration, its slide-lock holder, and the tool geometry exported by asFinger. The mount geometry comes from the corresponding source preset. [Pinned asFinger source](https://github.com/asEmbodiedAISyst/asFinger/tree/d905870be3da33f383374f25625d633f6f16fc4b)

| Configuration | Scene | Source preset |
| --- | --- | --- |
| Round pusher | `scene_round_pusher.xml` | `iphone17pro_default.json` |
| Square pusher | `scene_square_pusher.xml` | `square_rod.json` |
| Pad pusher | `scene_pad_pusher.xml` | `pad_finger.json` |
| Pad pusher with TPU tip | `scene_pad_tpu.xml` | `pad_finger.json` with `tip_split=1` |
| Pad pusher with TPU tip and e-skin pocket | `scene_pad_tactile.xml` | `pad_finger.json` with `tip_split=1` and `tactile=1` |
| Round pusher with reBot RS flange | `scene_rebot_rs_flange.xml` | `rebot_rs_flange.json` |

## Run the workbench

Open a scene with its complete project directory in Studio. Start at `home`, run the simulation, and move the `push_slide` position control from `0` to `0.06` m to push the free block. Return the control to `0` to move the carriage back. Reload the scene or reset to `home` to restore the block. The carriage, rails, and practice block are demonstration fixtures.

Use `workbench` for the overview or switch to an iPhone rear camera with `C_main`, `C_ultrawide`, or `C_tele`. The front camera frame `C_front` is available as an MJCF site. The camera model preserves asFinger’s field of view and resolution settings.

## Validation and provenance

The six scenes compiled in MuJoCo 4.0.1. Each completed two identical 2.5-second runs from `home`, with tool contact, 12.3–17.3 mm of block displacement, and no simulation warnings. The exact source presets, export results and per-scene measurements are recorded in [validation.json](validation.json).

The scene wrappers orient each original TCP along the same slide axis and retain the source meshes, collision primitives, inertia, frame sites, and cameras. The first five exports are relative to `F_mount`, the face of the reBot gripper connector. The direct-flange preset is relative to `F_robot`, the J6 flange. These standalone scenes use the workbench fixture at the mount face.

The tactile preset includes the split-tip geometry, e-skin recess, FPC groove, and PCB pocket. The source MJCF excludes the PCB electronics and cover, and treats the tool as one rigid body. Its mass is estimated from material densities, and its simpler collision primitives approximate the visual geometry. [Source MJCF export notes](https://asembodiedaisyst.github.io/asFinger/docs/user/mjcf/)

The package includes the upstream [MIT license](LICENSE) and [notice](NOTICE). The dimensional phone model uses published numerical measurements. The package includes the asFinger source-generated tool and phone meshes.
