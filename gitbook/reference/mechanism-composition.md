---
description: >-
  Describe a robot from its contact elements to its base, and use the same
  design parameters for fabrication and simulation.
---

# Mechanism composition

Start at the interaction the robot has to produce. A tip pushes an object, a foot bears a load, or a ball rolls on the floor. Work inward to decide what motion, sensing, and structure the interaction needs. Use these roles to identify parts and subassemblies, and [parts by robot](../robots-and-their-parts/robot-architecture.md) to see what can carry across projects.

| Assembly role    | What it contributes                                                                                                                                                               | What to specify                                                                                           |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| Contact Elements | Fingers and finger pads, toes, treads, balls, and other surfaces that exchange forces with the environment. A head can have its own contact element for a task that calls for it. | Contact shape, surface material, compliance, and the signals available to observe contact or deformation. |
| End Assemblies   | Grippers, hands, feet, and wheel-foot mechanisms arrange one or more contact elements to grasp, support, or roll.                                                                 | Element layout, motion and force transmission, replaceable parts, and clearances.                         |
| Local Joints     | A wrist, ankle, neck, or articulated waist changes pose or yields near an assembly or between body segments.                                                                      | Joint or flexure axes, ranges, stiffness, actuation, and the tasks that benefit from the extra mobility.  |
| Limb Mechanisms  | Arms, legs, wings, and fins extend reach or generate motion across an environment.                                                                                                | Reach, linkage geometry, force transmission, actuation, and the movement envelope.                        |
| Body Structures  | A trunk, chassis, or fixed workbench carries the assembly, defines a reference frame, and can house electronics and power.                                                        | Mounting frames, load paths, mass distribution, and space for compute, power, and communications.         |

A robot can omit, repeat, or combine these roles. A rigid wrist flange defines where a tool mounts and adds zero degrees of freedom. An articulated waist adds local motion and also joins body segments. A camera in a head can observe the environment from a sensing endpoint even when the head makes no contact. Record sensors at the interface they observe. At a contact surface, distinguish the measured signal from the inferred quantity, such as contact location, load, slip, or deformation.

Add a joint when the task needs a motion or compliance that the rest of the assembly cannot provide well. Compare the extra reach or contact quality against added mass, backlash, interference, and control effort. A fixed mount gives you a useful baseline.

## Read existing systems as compositions

These examples identify roles in the existing models. Use each guide for the available controls, model assumptions, and physical evidence.

| System                                                                 | Composition                                                                                                                                                                                                                                                       | Design choice to compare                                                                                                      |
| ---------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| [asProSoRo](../contact-sensing-and-manipulation/asprosoro/)            | A family of camera-observed compliant elements. [MetaFinger](../contact-sensing-and-manipulation/asprosoro/metafinger.md) illustrates a sensing element and [OmniNeck](../contact-sensing-and-manipulation/asprosoro/omnineck.md) illustrates local articulation. | Compare how geometry changes deformation under a prescribed displacement.                                                     |
| [asMagiClaw](../contact-sensing-and-manipulation/asmagiclaw/)          | Tactile fingertips join a two-finger gripper. The handheld and arm-mounted variants keep the gripper and sensing layout while changing its support.                                                                                                               | Compare how the same end assembly fits two demonstration setups.                                                              |
| [asFinger](../contact-sensing-and-manipulation/asfinger/)              | A pusher tip and phone-equipped tool mount to a slide fixture or, in the [simulation twin](../contact-sensing-and-manipulation/asfinger/rebot-twin.md), to a reBot arm.                                                                                           | Vary the contact geometry while keeping the test motion and tool frame fixed.                                                 |
| [asMagicKnife](../contact-sensing-and-manipulation/asmagicknife/)      | The blade is the contact element. The tool carries a compliant structure and a high-speed camera. The mounted scene adds an arm.                                                                                                                                  | Inspect the handheld and mounted layouts. The Studio models serve as visual references.                                       |
| [asOverDog](../locomotion-and-balance/asoverdog/)                      | Contact at the toes passes directly to closed-chain legs and then the chassis. The Bennett example has fixed foot tips.                                                                                                                                           | Compare the Bennett, planar, and spherical leg mechanisms without adding a separate active ankle.                             |
| [asRoBallet](../locomotion-and-balance/asroballet/)                    | The ball touches the floor. Three driven rollers touch the ball inside the drive assembly. The base and torso carry the drive and the upper-body joints.                                                                                                          | Separate roller–ball from ball–floor contact in the balance task. The arms and head form additional branches of the assembly. |
| [ASimpleDog Series](../locomotion-and-balance/asimpledog/)             | Each atlas design combines leg geometry and a choice of hip-joint order at the body-to-limb interface.                                                                                                                                                            | Compare nominal poses across the design atlas at matching stance conditions.                                                  |
| [asMagicBrain Platform](../platforms-and-tools/asmagicbrain-platform/) | A fixed workbench supports a [standalone hand](../platforms-and-tools/asmagicbrain-platform/standalone-leap-hand.md) or a [reBot arm with the hand mounted at the wrist](../platforms-and-tools/asmagicbrain-platform/rebot-with-leap-hand.md).                   | Compare direct mounting to the base with an arm that adds reach. The wrist adapter locates the hand rigidly.                  |

Use a connection list when describing an assembly. Give each component instance a revision, name its mating frames, and describe the relationship at each connection, such as a fixed mount or a joint. A four-bar leg also needs a loop-closing constraint. MuJoCo stores the main kinematic structure as a tree and supports equality constraints for connections that close loops. [MuJoCo modeling](https://mujoco.readthedocs.io/en/stable/modeling.html#kinematic-tree) · [Equality constraints](https://mujoco.readthedocs.io/en/stable/XMLreference.html#equality)

[Browse the contact elements, end assemblies, and proposed recompositions](component-origins.md).

## From design parameters to a repeatable test

Start with one named configuration of a component or assembly. Save enough information for another person to rebuild it and repeat the same test.

| Record     | What to keep                                                                                                                                                                                                                          |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Design     | Parameter names, units, tested values and valid ranges. Identify which dimensions drive the design, which are derived, and which stay fixed. Include the mating frames, mounting dimensions, and permitted motion.                    |
| Prototype  | Printable geometry or CAD, material, print orientation, and fit allowances. List the hardware that comes from a supplier and measure the assembled mass and critical dimensions.                                                      |
| Simulation | The matching MJCF, joint limits, mass and inertia, collision shapes, friction and compliance assumptions, and sensor frames. Keep visual geometry and collision geometry separate when the contact test calls for a simplified shape. |
| Evidence   | The same task, reset conditions, input, and observable outcomes in hardware and simulation. Mark which values were designed, assumed, or measured. Record the model, prototype, and test revisions with the results.                  |

Use the task to decide the level of simulation detail. Slip and deformation matter for contact work. Mass distribution and actuation limits matter for balance. Before training, check that the simulation and prototype respond comparably to the same input. Use observations the physical sensors can provide during deployment. Reserve simulator-only ground truth for measurement or training signals that the policy will not require at runtime. [MuJoCo modeling](https://mujoco.readthedocs.io/en/stable/modeling.html)

## Pilot example with asFinger

The round pusher makes a small first composition. The tip provides contact, the phone-equipped tool locates the camera and tip, and the slide fixture provides a base and a prescribed push. This test can run without a separate wrist or limb. The upstream generator already exports printable geometry and MJCF from a shared configuration. [asFinger generator](https://github.com/asEmbodiedAISyst/asFinger#quick-start) · [Round pusher in Studio](https://asimplemagic.com/?sample=asfinger-round-pusher)

### Local simulation check

The draft trial used the pinned round-pusher configuration and changed only the input `rod_D`. The tip radius follows the rod diameter in this preset. Both variants generated an STL and a MuJoCo scene, kept the same `F_mount` pose, and used the same tip coordinate frame alignment and a 37 mm initial tip-to-block gap. Each variant ran twice in MuJoCo 4.0.1 with the same 60 mm position target over 2.5 seconds.

| Rod diameter | Tip radius | Estimated assembly mass | Simulated block travel |
| ------------ | ---------- | ----------------------- | ---------------------- |
| 15 mm        | 7.5 mm     | 357.1 g                 | 13.247 mm              |
| 16 mm        | 8.0 mm     | 363.1 g                 | 13.283 mm              |

Both variants made tip contact and completed the runs without MuJoCo warnings. These results establish an export-and-test workflow for two configurations. Physical fit, mass, and contact response still need to be measured. [Pinned design input](https://github.com/asEmbodiedAISyst/asFinger/blob/d905870be3da33f383374f25625d633f6f16fc4b/hardware/configs/iphone17pro_default.json) · [Fixture validation](https://github.com/ASimpleMagic/asMenagerie/blob/main/asfinger/validation.json)

### Match the prototype test

Print the two variants, check fit and mass, and estimate friction against the actual block and table materials. Keep the same push command and initial gap relative to the tip. In repeated hardware and simulation trials, compare block travel, yaw, first-contact timing, and camera visibility. The current fixture uses simplified rigid-body contact. Test soft-tip deformation and camera-based contact estimates separately before using them as policy observations. [asFinger MJCF notes](https://asembodiedaisyst.github.io/asFinger/docs/user/mjcf/)
