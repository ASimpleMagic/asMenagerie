# asMagicKnife System

Two visual-only scenes illustrate the Design & Learning Research Group’s asMagicKnife food-cutting research system. Open the full project in Studio and select its entry model.

| Configuration | Entry model | Inspection |
| --- | --- | --- |
| Handheld | `scene_handheld.xml` | Orbit around the fixed V11 assembly or select the `assembly_overview` and `grip_detail` cameras. |
| Robot-arm mounted | `scene_arm_visual.xml` | Inspect the mounting bracket and tool on a simplified reBot B601-RS. Edit the six hinge poses with simulation paused. |

The scenes use tessellated lab-authored parts and generic shapes for commercial components. They are intended for inspecting assembly layout and viewpoints. The per-scene validation records and source notices describe the geometry and checks.

## Research credit

Dunxing Zhang, Mohamad Halwani, Jinqi Wei, Zhibin Li, Tianyu Wu, Fang Wan, and Chaoyang Song. *asMagicKnife: High-Speed Vision-based Deformable Perception for Food-Cutting Demonstrations with Rigid Polyhedral Networks*. Manuscript. [asMagicKnife research project](https://ancorasir.com/zhang2027asmagicknife/)

## License

The lab-authored meshes and original display geometry use the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) and [arm sources](ARM-SOURCES.md) for credits, source licenses, and changes made for Studio.
