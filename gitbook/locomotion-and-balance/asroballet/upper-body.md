# Humanoid upper body on a fixed stand

[Open in Studio](https://asimplemagic.com/?sample=asroballet-upper-body)

The original torso, two arms, neck, and head sit on a fixed stand. The scene retains the original joint ranges and ten position actuators. Each arm has shoulder pitch, roll, and yaw plus an elbow joint. The neck and head each have one joint.

The preview shows both arms and the head moving on the fixed stand.

![The humanoid torso stays on the stand as its arms sweep and its head turns](../../.gitbook/assets/asroballet-upper-body.gif)

## Run in Studio

1. Open the sample. The main editor opens `upper_body/scene.xml`, and the simulator loads the assembly in the neutral pose.
2. In the simulator, open **Inspector → Controls**. Select **Run** and move one or more joint sliders to exercise the arms or head.
3. Pause and select **home** from the simulator’s **Keyframe** menu to restore the original arms-down pose. Select **neutral** to return to the opening pose.

In native MuJoCo 4.0.1, forty individual actuator sweeps from the two reset poses ran with zero contacts and a maximum settled position error of 0.92°. The mount stayed fixed throughout the tests. The sweeps cover ±0.30 rad about each reference pose. [asRoBallet hardware design](https://arxiv.org/html/2604.24916v1#S2)

[asRoBallet architecture](asroballet-architecture.md) · [Full floating-ball robot](floating-ball.md)
