# DownDraft 5015 low front mount, ZeroG version

Voron DownDraft's low front mount for the dual-5015 toolhead, with the lit Voron logo replaced by the ZeroG mark and
a two-colour pattern, Orbits, in place of Voron's Brick, Hex and VORON patterns. For the ZeroG rebuild.
Made on 2026-12-03 and 2026-12-04. Four other patterns and a plain version were made too and dropped on
2026-12-04, when the pattern was also made deeper. This version has not been printed or fitted yet.

![The Orbits pattern as seen from the front](preview.png)

## What is here

| File | What it is |
|---|---|
| `[a]_5015_Front_Mount_Low_ZeroG_Orbits.3mf` | Front mount with the Orbits pattern: two bodies, `Main` and `Inlay` |
| `[c]_LED_Diffuser_ZeroG.stl` | Logo diffuser with ZeroG-shaped ribs, for a clear or natural filament |
| `[o]_LED_Diffuser_Mask_ZeroG.stl` | Diffuser mask with one opening for that diffuser, for an opaque filament |
| `front_mount_zerog.py` | Builds all of the above, and `preview.png`, from the files in `upstream/`. `../front-mount-nefario/` uses this script and `upstream/` too |
| `upstream/` | The unchanged Voron files the script reads, at their paths in the DownDraft repository |

The new diffuser and mask replace Voron's `[c]_LED_Diffuser.stl` and `[o]_LED_Diffuser_Mask.stl`; the stock
diffuser's bars do not fit the new logo cut. The LED carrier behind them is unchanged.

## Where it comes from

- **Voron DownDraft**, https://github.com/VoronDesign/voron-downdraft, GPL-3.0. The files in `upstream/` are
  byte-for-byte those of commit `1115c4d` (2026-12-03), unchanged since v1.0 (`8c96c09`): the Hex pattern
  model `STLs/Extras/Front_Mount_Cutter_Models/[a]_5015_Front_Mount_Low_Hex.3mf`, and
  `STLs/Common_Parts/LED_Mounts/Logo_LED/[c]_LED_Diffuser.stl` and `[o]_LED_Diffuser_Mask.stl`, each with the
  README of its folder. The Brick and VORON pattern models sit beside the Hex one upstream and are not kept here.
- **The ZeroG mark** is the first polygon of `docs/assets/images/logo-zerog.svg` in
  https://github.com/ZeroGDesign/docs (commit `93efa7d`). Its 21 points are written out in the script.

## What was changed

Front mount, starting from the Hex pattern model with its pattern filled back in:

- The three bars of the Voron logo are filled, from the face to the floor of the diffuser pocket behind it.
- The ZeroG mark is cut through in the same place, 10.2 mm tall, with strokes 1.47 mm wide. The cut has a 0.2 mm
  chamfer on the pocket side and none on the face (Voron's has 0.4 mm on both).
- The pattern, Orbits: the lit logo is the sun. A ring round it, then eight orbits as 0.7 mm lines, each with its planet
  (Earth has its moon, Jupiter its bands, Saturn its ring), and an asteroid belt of dots between Mars and
  Jupiter. Mercury, the first planet out, is also the name of ZeroG's printer. The sizes and distances are
  not to scale. No frame or hexagons; the lines stop 0.9 mm short of the edge.
- Slivers of the main colour under 0.6 mm wide between lines were made part of the inlay, and scraps of
  inlay under 0.4 mm were dropped.
- The pattern is 0.6 mm deep: three 0.2 mm layers. Upstream's patterns are 0.4 mm deep, and so was this one
  until 2026-12-04; the owner judged that the colours bled a little at that depth.

Everything else on the mount is as in Voron's pattern models: outline, screw holes, fan opening, the back.

Diffuser: the base is Voron's up to the top face the logo bars stood on. In place of the bars it has a 1.2 mm
step in the outline of the mark, which fills the mask's opening, and on that the mark itself as ribs 0.8 mm tall
and 1.27 mm wide, which reach 0.8 mm into the front mount's cut, as Voron's bars do.

Mask: Voron's, with its three logo openings filled and one opening in the outline of the mark cut in the floor.

Clearances: 0.1 mm a side between the ribs and the cut, 0.15 mm a side between the step and the mask's opening.

## Which way up

On the toolhead the logo is at the top and the two legs point down beside the nozzle. The Voron logo looks the
same upside down, so the part alone does not show this; the render in the DownDraft repository
(`Images/DownDraft.png`) does. The mark and the patterns are drawn to read correctly that way round.

## Things to know

- **Thin ribs inside the logo.** Two strips of the front mount run into the mark: 0.74 mm wide and 2 mm long, and
  0.98 mm wide and 5.5 mm long, both the full 3.1 mm thickness. They are the narrowest things on the part.
- **The plain upstream STL is not the same part as the pattern models.** `STLs/Dual_5015/[a]_5015_Front_Mount_Low.stl`
  has four small tabs inside the fan opening, about 2 to 8 mm above the face, that the three pattern models do not have,
  and a few other small differences. Both are from the v1.0 commit. This mount follows the pattern models. What the
  tabs are for was not found out.
- **Fine detail.** The orbit lines are 0.7 mm wide, the asteroid dots 1.0 to 1.3 mm across, the moon
  1.2 mm, Jupiter's bands 0.7 mm and Saturn's ring 0.55 to 0.75 mm. They ask a lot of the first layer.
- **The asteroid belt uses a fixed random seed**, so a rebuild gives the same dots. Change the seed in the
  script for a different scatter.

## Printing

As upstream: face down as loaded, no supports.

- Two colours: load the `.3mf`, answer yes when the slicer asks whether to load it as one object with several parts,
  and give `Inlay` the second filament. Only the first three 0.2 mm layers use it.
- One colour: delete or hide `Inlay` and print `Main`; the pattern is then a 0.6 mm recess.
- Diffuser and mask: as loaded, flat face down.

## Checked

By the meshes, not on parts:

- Every output is a closed solid. `Main` and `Inlay` do not overlap and together make exactly the mount without
  a pattern. `Inlay` runs from the face to 0.6 mm above it.
- With the diffuser and mask moved to where they sit in the pocket, neither overlaps the front mount or the other.
  The same test on Voron's own three parts gives no overlap either, which is how the positions were confirmed.
- The mount slices in OrcaSlicer 2.5.2 without warnings (195 layers at 0.15 mm), as the diffuser and mask did
  when they were made; those two files have not changed since. That was with one filament, so the two-colour
  load in the slicer is not proven.

## Rebuilding

`pip install numpy shapely manifold3d pillow`, then `python front_mount_zerog.py` in this folder. Built with
Python 3.14, numpy 2.5.5, shapely 2.2.0, manifold3d 3.5.5 and pillow 13.0.0; a second run gives byte-identical files.

## Licence

The mount, diffuser and mask are changed versions of Voron DownDraft parts, which are GPL-3.0, as is the script.
The mark is ZeroG's logo, and ZeroG's repositories are under CC BY-NC-SA 4.0 (https://zerog.one/). The two
licences do not combine: GPL-3.0 does not allow a non-commercial condition. That does not matter for printing these
for one's own printer. Whether these files can be published as they are is not settled.
