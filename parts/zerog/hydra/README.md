# Hydra printed parts

The printed parts of ZeroG's Hydra, the three-point kinematic Z conversion going onto the ZeroG rebuild:
an arm and a Z stepper mount for each of the left, right and rear positions, the Mini Tanks, and three small parts.
All of it is ZeroG's own and unchanged. Nothing here is recorded as printed yet.

## What is here

| Path | Contents |
|---|---|
| `upstream/STLs/Arms/` | `Left_Arm.stl`, `Right_Arm.stl`, `Rear_Arm.stl` |
| `upstream/STLs/Stepper_Mounts/` | `Left_Stepper_Mount.stl`, `Right_Stepper_Mount.stl`, `Rear_Stepper_Mount.stl` |
| `upstream/STLs/Misc/` | `Chain_End.stl`, `2020_Cable_Tie.stl`, `Wago_221_Triple.stl` |
| `upstream/docs-site/` | `a_MGN9C_12x5.stl`, the Mini Tanks for MGN9C carriages in the 12 x 5 size |
| `upstream/LICENSE`, `upstream/README.md` | The Hydra repository's licence text and readme |
| `hydra.3mf` | The owner's Bambu Studio project for the six arms and mounts (below) |

## Where it comes from

Two ZeroG sources hold these parts, and the same files appear in both under different names:

- **The Hydra repository**, https://github.com/ZeroGDesign/Hydra (branch `Hydra1`, commit `6add44f`, 2026-10-28).
  Everything under `upstream/STLs/`, plus `LICENSE` and `README.md`, is byte-for-byte from there and sits at its
  path and name in that repository.
- **The docs site's configurator**, https://docs.zerog.one/manual/build/hydra/printed_files, which zips files from
  https://github.com/ZeroGDesign/docs/tree/gh-pages/docs/assets/stl/hydra (commit `dc8f6b2`, 2024-06-29).
  The owner's download of 2026-12-03 held ten files. Nine are identical to Hydra repository files and are stored
  under the repository's names (`Hydra_Left_Arm.stl` is `STLs/Arms/Left_Arm.stl`, `ChainEnd.stl` is
  `STLs/Misc/Chain_End.stl`, and so on). The tenth, `a_MGN9C_12x5.stl`, exists only on the docs site and is kept
  in `upstream/docs-site/` under its own name.

Git blob hashes were compared on 2026-12-02 and 2026-12-03.

## The Mini Tank file

`a_MGN9C_12x5.stl` is not the same file as the Hydra repository's `STLs/Mini_Tanks/Mini_Tank_12x5_9C.stl`.
Measured from the meshes on 2026-12-03:

| File | Footprint | Height | Volume |
|---|---|---|---|
| `a_MGN9C_12x5.stl` (docs site, here) | 43.0 x 60.8 mm | 12.38 mm | 8.04 cm3 |
| `Mini_Tank_12x5_9C.stl` (Hydra repository, not copied) | 28.9 x 20.0 mm | 12.40 mm | 2.61 cm3 |

The docs-site file has three times the volume on a larger footprint, which fits a plate of all three tanks against
a single one in the repository. Whether the tank itself differs between the two has not been checked.
The repository also has ten other Mini Tank sizes (`11-7x3` to `12x4-5`).

## Still upstream only

- `STLs/Mini_Tanks/` in the Hydra repository: the eleven single Mini Tanks.
- `STLs/Misc/Wago_221_Fabreeko_Heater.stl`.
- `CAD/`: `Hydra_5Plus.zip` and `Hydra_5pro.zip` (about 25 MB each), `Hydra 370 Bed Drawing.pdf` and
  `Hydra 255 Bed Drawing.pdf`.

The bill of materials and build pages start at https://docs.zerog.one/manual/build/hydra/introduction.

## Printing

`hydra.3mf` is a Bambu Studio project made by the owner on 2026-12-03. It holds the three arms and three stepper
mounts on three plates, set up for the Bambu Lab P1S with a 0.4 mm nozzle: process preset `Voron` (0.2 mm layers,
0.4 mm lines, 4 walls, 40% infill) and filament `ABS (Overture) @Gru`. These are read from the project file;
whether the plates have been printed is not recorded.

ZeroG's own print settings are at https://docs.zerog.one/standard/print/settings (not read yet).

## Licence

Everything in this folder is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
(CC BY-NC-SA 4.0, https://creativecommons.org/licenses/by-nc-sa/4.0/), not under the GPL-3.0 that covers the rest
of this repository. The design is by ZeroG (https://github.com/ZeroGDesign); the full licence text is in
`upstream/LICENSE`. Any changed version kept here must stay under CC BY-NC-SA 4.0, credit ZeroG, and say what was
changed.
