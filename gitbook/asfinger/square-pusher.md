---
description: Compare a flat 10 mm square tip with the round asFinger tool in Studio.
---

# Square pusher

The earlier design uses a 10 × 10 mm rod with a flat end and places `T_tcp` at the center of that face. It shares the round pusher’s phone holder and nominal rod pose. [Source preset](https://github.com/asEmbodiedAISyst/asFinger/blob/d905870be3da33f383374f25625d633f6f16fc4b/hardware/configs/square_rod.json)

[Open in Studio](https://asimplemagic.com/?sample=asfinger-square-pusher)

## Try it in Studio

Confirm that **Entry model** is `scene_square_pusher.xml`. Select **Run**, then advance `push_slide` under **Inspector → Controls** and orbit the scene to inspect the flat end. Reset and try the same movement with the [Round pusher](round-pusher.md).

The workbench provides a common view of the two geometries. It uses the collision approximations from the generated MJCF. [Family guide](../asfinger.md) · [MuJoCo export documentation](https://asembodiedaisyst.github.io/asFinger/docs/user/mjcf/)
