# BallBot base with ballast

[Open in Studio](https://asimplemagic.com/?sample=asroballet-ballbot)

The BallBot base is the balancing drive from asRoBallet. Three driven omni-wheels act on the free sphere, which rolls on the floor. A rigid 7.73 kg ballast represents the mass, center of mass, and inertia of the original upper body in its upright reset pose. The ballast center is about 302 mm above the torso mount. The scene retains the original contact geometry, wheel actuators, and controller frames.

The preview shows the BallBot rolling out and back under the published velocity-tracking policy.

![The BallBot balances on its sphere as it rolls across the checkerboard floor and returns](../../.gitbook/assets/asroballet-ballbot.gif)

## Run in Studio

1. Open the sample. The main editor opens `ballbot/scene.xml`, and the simulator loads the model paused.
2. Select **Station keeping**, choose **Reset upright**, and select **Run policy**. The readout shows elapsed time, roll, and pitch.
3. Pause and choose **Reset upright** before switching to **Velocity tracking**. Set the forward, lateral, and yaw targets, then select **Run policy**. The readout shows measured velocity in the controller frame.

In native MuJoCo 4.0.1, two repeats of each trial matched. Over 20 seconds of station keeping the base drifted at most 9 cm, with peak absolute roll or pitch of 0.87°. Four 10-second velocity trials covered forward, lateral, yaw, and combined commands, with peak absolute roll or pitch of 2.18°. These results apply to the reference ballast in simulation. A payload with different mass properties needs its own validation. [asRoBallet control and dynamics](https://arxiv.org/html/2604.24916v1#S3)

[asRoBallet architecture](asroballet-architecture.md) · [Full floating-ball robot](floating-ball.md)
