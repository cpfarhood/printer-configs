# Nebula stepper tower bottoms

The bottom halves of the two rear stepper towers from ZeroG's Nebula, the enclosed frame for the Mercury One.1.
They are ZeroG's stock tower bottoms with a short tail at the back, and they are the rear motor mounts chosen
for the ZeroG rebuild. Both files are ZeroG's and unchanged. Nothing here has been printed yet.

## What is here

| Path | Contents |
|---|---|
| `upstream/STLs/Misc/Nebula_Left_Stepper_Bottom.stl` | Left bottom: 60 x 65 x 40.45 mm, 33.5 cm3 |
| `upstream/STLs/Misc/Nebula_Right_Stepper_Bottom.stl` | Right bottom: the same size, 34.3 cm3 |
| `upstream/LICENSE`, `upstream/README.md` | The Nebula repository's licence text and readme |

Both STLs load with the base on the bed.

## Where it comes from

https://github.com/ZeroGDesign/Nebula (branch `Nebula1`, commit `56f493a`, 2026-10-28). The four files are
byte-for-byte from there and sit at their paths in that repository; git blob hashes were compared on 2026-12-04.
The two STLs have not changed since the repository's first upload (`a2da553`, 2025-05-16).

## What differs from the stock bottom

Compared on 2026-12-04 with `STLs/Stepper_Towers/a_Stepper_Mount_Bottom_Left.stl` from
https://github.com/ZeroGDesign/MercuryOne (branch `MercuryOne.1`, commit `554a5e7`):

| | Stock bottom | Nebula bottom |
|---|---|---|
| Footprint | 60 x 57 mm | 60 x 65 mm |
| Height | 40.45 mm | 40.45 mm |
| Motor axis, motor posts, frame and other holes | reference | at the same positions |
| Hole under the motor shaft | 22.0 mm | 22.3 mm |
| Extra | none | one M3 hole (3.4 mm, with a 7.0 mm head pocket from above) in the tail |

The extra 8 mm is a tail at the back of the 20 mm strip that lies on the side extrusion, as thick as the 10 mm
base. Its hole is 60 mm from the front end of the part, 9 mm behind the stock part's last hole.
Neither part has a seat for a bearing under the motor shaft: the hole there is clearance.

Only the left pair was compared hole by hole. The right Nebula bottom has the left one's holes mirrored, read at
two heights in the base.

## How the rebuild uses them

The plan of 2026-12-04, with nothing built yet:

- The two top side extrusions (2020, measured by the owner at 554.04 mm) are replaced with 600 mm ones, which
  puts extrusion under the part of each tower that hangs off the back of the stock frame. The towers and
  motors stay in the stock position, so the belts keep their stock length.
- Each tower bolts down as the stock one does, with one M5 screw into the top slot of the side extrusion and
  one into the top slot of the rear cross extrusion, which stays where it is. The tail's M3 screw goes into the
  top slot of the new length.
- The owner's figure is that about 8 mm of extrusion is left behind the tower. From the stock tower's position
  in ZeroG's Hydra assembly on a 555 mm extrusion it comes to 5 mm. Either way the two ends become the rearmost
  points of the printer and are meant to carry wall bumpers.
- A cross extrusion between the two new ends is optional. Nebula's own frame has one there.

Nebula's frame drawing (`CAD/Nebula_370-Frame_Drawing.pdf` in the repository, Rev B, marked "Beta Release") gives
its two gantry-level Y pieces as 2020 x 600 mm with 5 mm through holes 10 mm from each end and 55 mm from one end.
The rest of its parts list: 2x 2040 x 600 mm bottom Y, 3x 2020 x 498 mm bottom X, 2x 2020 x 498 mm "Hydra X",
4x 2020 x 800 mm uprights, 4x 2040 x 510 mm uprights, 1x 2020 x 510 mm Hydra upright, 2x 2020 x 538 mm and
2x 2020 x 560 mm. The rebuild takes only the 600 mm top pieces from that; its bottom ring stays at stock length.

## Why not the inside-frame towers

A third-party set of rear towers with a bearing under the motor shaft ("Mercury One.1 Inside Frame Double Shear
Stepper Towers" by Seffyr, https://www.printables.com/model/1285738-mercury-one1-inside-frame-double-shear-stepper-tow)
was tried here first and dropped the same day, 2026-12-04, before it was ever committed. What was measured from
its files:

- Its bearing sits 22.7 to 26.7 mm below the motor's mounting face, so the shaft has to be about 27 mm long to
  pass through it. The rebuild's motors have 24 mm shafts, which reach 1.4 mm into the bearing.
- The towers sit 32.5 mm further forward than the stock ones and are solid where ZeroG's Hydra assembly has the
  last 15 mm of each Y rail. The Y carriage stops against them 15 mm sooner than at the end of the rail.
- With the Voron Chariot carriage and DownDraft toolhead (`../chariot/`, `../downdraft/`), the nozzle sits
  41.0 mm in front of the X extrusion's front face. Against ZeroG's Hydra assembly that leaves it about 11 mm
  short of the rear edge of the print sheet with those towers, and about 4 mm past it with the towers in the
  stock position.

These figures come from bounding boxes and bores read out of ZeroG's, Voron's and the tower author's CAD files.
Nothing was measured on the printer.

## Still upstream only

- The tower tops. The Nebula repository has no top halves; the stock ones are
  `STLs/Stepper_Towers/a_Stepper_Mount_Top_Left.stl` and `a_Stepper_Mount_Top_Right.stl` in the MercuryOne
  repository. That the Nebula bottoms take the stock tops is assumed from the matching posts, not checked.
- Everything else in the Nebula repository: the frame drawings and full assemblies under `CAD/`, the panel
  DXFs, and the door, skirt, panel and electronics-cover STLs.

## Not checked

- **The fit on this frame.** ZeroG's Hydra assembly draws the top side extrusions as notched 2040; the owner's
  are 2020, as Nebula's are. How the 600 mm pieces join the rear uprights 46 mm in from their ends has not
  been looked at.
- **Where the tail's hole lands** on the new extrusion, and whether anything is in its way there.
- **Print settings.** ZeroG's are at https://docs.zerog.one/standard/print/settings (not read).

## Licence

Everything in this folder is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
(CC BY-NC-SA 4.0, https://creativecommons.org/licenses/by-nc-sa/4.0/), not under the GPL-3.0 that covers the rest
of this repository. The design is by ZeroG (https://github.com/ZeroGDesign); the full licence text is in
`upstream/LICENSE`. Any changed version kept here must stay under CC BY-NC-SA 4.0, credit ZeroG, and say what was
changed.
