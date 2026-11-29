# asFinger · reBot B601-RS simulation twin

Open `scene_rebot_twin.xml` in ASimpleMagic Studio. The arm starts in the setup's home pose with the printed asFinger pusher and a simplified iPhone 17 Pro in its case. The whiteboard and 40 mm cube are free bodies inside the photo box.

Choose **Run** and open the simulator's **Controls**. Each of the six `jointN_offset_rad` sliders sets a position offset from home in radians. Move one slider at a time to explore the arm around home. Set each offset to zero to return toward home, or use the `home` keyframe for a full scene reset. The `operator` camera reproduces the overview with the front and top of the box hidden. The `top` and `wrist` cameras use the published reference setup.

The Studio scene uses torque-limited position control and gravity compensation so the demo can run entirely inside the simulator. The original Python controller uses the same arm dynamics and sends joint torques through its native simulator backend. Use the [original twin guide](https://asembodiedaisyst.github.io/asFinger/docs/user/simulation-twin/) for that controller and the source's offline camera tone processing.

Only the pusher's contact shapes, phone proxy, photo-box floor and loose objects participate in collision. Link meshes and box walls are visual. Scene contact and estimated friction support illustration. Camera poses are specific to the published reference setup.

See [Source and licenses](SOURCE.md) for the exact input revisions and changes in this edition.
