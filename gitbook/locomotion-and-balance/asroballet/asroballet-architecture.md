---
description: >-
  Break down asRoBallet into a proposed BallBot base, a dual-arm humanoid upper
  body, and shared infrastructure.
---

# asRoBallet architecture

**asRoBallet = BallBot base + humanoid upper body + sensing, compute, and power.** The BallBot base includes the ground-contact sphere, three driven omni-wheels, and the carrier that supports the payload. A standalone BallBot base is a proposed library entry. [asRoBallet hardware design](https://arxiv.org/html/2604.24916v1#S2)

## Assemblies and interfaces

| Assembly                      | Breakdown                                                                                                                                                                                                                              | What the boundary must describe                                                                                                                                                                                                                                  |
| ----------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **BallBot base**              | A carrier holds three driven omni-wheels spaced 120° apart. Each wheel hub drives through freely spinning rollers against the 220 mm coated sphere. The sphere rolls against the floor.                                                | Define the payload mount and body reference frame. Record the supported mass, center of mass, inertia, and power budget. Keep the wheel–ball and ball–floor contact pairs distinct.                                                                              |
| **Humanoid upper body**       | The torso and shoulder frame carry two **arms** with shoulder pitch, roll, and yaw plus an elbow joint, and a **neck and head** with yaw and pitch. The physical arms carry tactile spheres at their ends.                             | Record the torso mounting frame, initial pose, arm-end frames, joint ranges, cabling, and load. The upper body transmits loads back into the balancing base as the arms move.                                                                                    |
| **Robot-side infrastructure** | The published build uses a spine-mounted iPhone 12 Pro for visual-inertial odometry, and an onboard compute unit with IMU, battery, real-time compute, and inference. The asMagic App adds human–robot interaction and mobile sensing. | Record device revisions, mounting and calibration, feedback frame and rate, command interface, and power. The paper identifies the installed compute hardware for this build. Use the asBrain Box record for configurations that specify its installed revision. |

The published design grew out of asOverDog. The lab reused compute and perception infrastructure and reassigned some RobStride 01 actuators to the upper body. The spherical drive uses RobStride 05 actuators. Credit the lab for the integrated design and record the actuators, phone, and computer as individually sourced parts. [Design lineage and hardware](https://arxiv.org/html/2604.24916v1#S2) · [iOS sensing and interaction](https://arxiv.org/html/2604.24916v1#S4)

In the current MJCF, the torso and wheel mounts share `base_link`. The sphere has its own body. A separate reusable base would need an explicit mounting boundary. The reference sites `imu_site`, `slam_site`, and `ball_site` give an existing starting point for documenting the frames. The arm-end spheres in these Studio models use rigid collision geometry. [MJCF assembly](https://github.com/ASimpleMagic/asMenagerie/blob/main/asroballet/common/base_contents.xml)

## What we can run today

| Existing configuration                    | What it lets you inspect or repeat                                                                                                                                   | Launch                                                                   |
| ----------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| [Floating-ball balance](floating-ball.md) | Full robot with a freely moving sphere. From `upright`, run the published 100 Hz station-keeping or velocity-tracking policy, which commands the three drive wheels. | [Open in Studio](https://asimplemagic.com/?sample=asroballet)            |
| [Ball-joint variant](ball-joint.md)       | Full robot with a spherical joint connecting the ball and base. Inspect the constraint and use the manual controls.                                                  | [Open in Studio](https://asimplemagic.com/?sample=asroballet-ball-joint) |

The basis for comparison is the full system. The balance policies were developed for the original embodiment and observation/action mapping. The upper-body joints have their own position controls, and upper-body pose affects balance through its mass distribution. A BallBot base or upper body that can be loaded independently would be a new sample. [Policy and dynamics](https://arxiv.org/html/2604.24916v1#S3) · [MuJoCo validation](../../../asroballet#closed-loop-validation)

## How to validate the split

1. **BallBot with ballast.** Extract the drive and sphere with the existing contacts. Match the reference payload mass, center of mass, and inertia with ballast in simulation. Compare upright hold, roll and pitch, velocity tracking, and wheel effort against the full model. Repeat with a representative instrument payload and tune control for that payload as needed.
2. **Upper body on a fixed stand.** Hold the original torso mounting pose. Exercise both arms and the neck independently, check reachable poses and self-clearance, and record the tool frames. This gives the upper body a test independent of the ball drive.
3. **Integrate the two.** Reproduce the full-robot balance baseline with the arms held at the reference pose, then introduce measured arm motion. Compare balance, wheel effort, and reach as one trial. A mobile manipulation example would also need a coordinated controller and a task with explicit contact and load conditions.

This would give the library three records. **BallBot** would document which payloads the base can carry, the **humanoid upper body** would have its own fixed-stand tests, and **asRoBallet** documents the integrated configuration already tested.

[Back to parts by robot](../../robots-and-their-parts/robot-architecture.md#locomotion-and-balance)
