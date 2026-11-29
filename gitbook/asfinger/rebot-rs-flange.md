---
description: Inspect the round asFinger tool with a direct-mount plate for the reBot B601-RS rotor.
---

# Round pusher with reBot RS flange

This round pusher mounts directly to the reBot B601-RS joint-6 rotor. The preset specifies four M3 holes on a 27 mm pitch circle and uses the rotor face as its model frame. The original round preset places the tool at the adapter’s mounting face. [Direct-mount preset](https://github.com/asEmbodiedAISyst/asFinger/blob/d905870be3da33f383374f25625d633f6f16fc4b/hardware/configs/rebot_rs_flange.json) · [MuJoCo export documentation](https://asembodiedaisyst.github.io/asFinger/docs/user/mjcf/)

[Open in Studio](https://asimplemagic.com/?sample=asfinger-rebot-rs-flange)

## Try it in Studio

Confirm that **Entry model** is `scene_rebot_rs_flange.xml`. Orbit around the rear of the tool to inspect the mounting plate and compare it with the [Round pusher](round-pusher.md). Select **Run** and use `push_slide` under **Inspector → Controls** to exercise the tool on the same slide fixture.

The workbench isolates the tool geometry. Open the [reBot B601-RS simulation twin](rebot-twin.md) to explore the as-built tool mounted on the simulated arm. [Family guide](../asfinger.md)
