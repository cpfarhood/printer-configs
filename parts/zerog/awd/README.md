# AWD front motor mounts

The front-only all-wheel-drive mod for the ZeroG rebuild: a bottom and a top motor mount for each front corner.
The mod is by stanciuandrei_ and lives in a fork of ZeroG's UserMods repository:
https://github.com/Stanciu-Andrei/UserMods/tree/main/Mercury_One/stanciuandrei_/AWD_Mod/AWD_MotorMounts_Front
The author marks it as still in testing. Nothing here has been printed yet.

ZeroG's own UserMods repository (https://github.com/ZeroGDesign/UserMods, GPL-3.0) does not contain the mod yet:
the author's pull request for it, https://github.com/ZeroGDesign/UserMods/pull/27, was still open on 2026-12-02.
Until it merges, the fork above is the only source.

## What is here

| Folder | Contents |
|---|---|
| `upstream/` | The GitHub folder above, copied unchanged at commit `fc5d730` (2026-12-02): `README.md` (bill of materials, belt paths, sample Klipper config), `IMAGES/`, `STEP/` (STEP and Fusion 360 files for the four mounts) and `STLs/` (the four `*_8.5mmPulley.stl` mounts and `AWD_x_endstop_block_PLUS.stl`) |

Print from `upstream/STLs/`. An older version of the four mounts is on Printables (model 1016322, dated
2024-09-23, against 2024-11-02 for the STLs here): its tops are 4 mm shorter and its bottoms about a third lighter,
so do not mix the two. The bill of materials calls for 8.5 mm GT2 20-tooth pulleys. The right top is 10 mm taller
than the left by design, and every mount loads with a flat face of about 1480 mm2 on the bed.

Points from the upstream README that affect the build: the X-joint bearing stacks and pulleys must be flipped
upside down, the X and Y motors swap and reverse because of the new belt path, and the two front motors are
configured as `stepper_x1` and `stepper_y1`.

Both bottoms have a pocket on the motor axis, 13.2 mm across and about 4.5 mm deep (12.5 to 17 mm above the bed as
loaded, over a 5.8 mm bore), which seats a 695 bearing (5 x 13 x 4 mm) to support the free end of the motor shaft.
It is optional: the front-only parts list does not mention it, and the full-AWD variant's README lists it as
"double shear", needing four 695-2RS bearings and motors with shafts at least 35 mm long. With shorter shafts the
pocket stays empty. (Measured from the STLs 2026-12-02; the bottoms are the same files in both variants.)

## Licence

Everything in this folder is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
(CC BY-NC-SA 4.0, https://creativecommons.org/licenses/by-nc-sa/4.0/), not under the GPL-3.0 that covers the rest
of this repository: the mod derives from the ZeroG Mercury One.1 design (https://github.com/ZeroGDesign/MercuryOne),
which is CC BY-NC-SA 4.0, and inherits it. (The UserMods repository the mod sits in carries a GPL-3.0 licence file;
the stricter CC terms are the ones followed here.) Any changed version kept here must stay under CC BY-NC-SA 4.0,
credit ZeroG and stanciuandrei_, and say what was changed.
