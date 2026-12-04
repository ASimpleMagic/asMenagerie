# Changelog

## 2026-12-04

- Added a standalone BallBot base with inertially equivalent ballast and a
  standalone humanoid upper body on a fixed stand.
- Validated the published balance and velocity policies on the BallBot sample
  and ran actuator sweeps on the fixed-stand sample in MuJoCo 4.0.1.

## 2026-11-22

- Added the `upright` reset keyframe to the floating-ball scene and validated
  the published station-keeping and velocity-tracking policies in MuJoCo 4.0.1.
- Added the floating-ball and spherical-joint variants from Newton asset revision
  `f8fb7abcbeba2318814a74f3eeb02780ad7925d6`.
- Packaged both variants with top-level scenes and shared assets. Set the
  floating-ball scene as the Menagerie default.
