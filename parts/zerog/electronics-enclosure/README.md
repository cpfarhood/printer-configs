# Electronics enclosure

ZeroG's electronics enclosure for the ZeroG rebuild: a printed skirt that turns the space under the frame into an
electronics bay, with DIN-rail mounts for the boards and power supplies.
The files are ZeroG's own and are unchanged. Nothing here has been printed or cut yet.

## Where it comes from

The owner built the set on 2026-12-03 with the configurator at
https://docs.zerog.one/manual/build/electronics_enclosure/printed_files, which zips the chosen files in the browser.
Every file is byte-for-byte the one in ZeroG's docs repository,
https://github.com/ZeroGDesign/docs/tree/gh-pages/docs/assets/stl/electronics_enclosure, at commit `dc8f6b2`
(2024-06-29; that folder last changed in `f3c8bab`, 2024-04-13), with the same names and layout
(git blob hashes compared 2026-12-03).

## What is here

`upstream/` holds the configurator's output as downloaded, plus the docs repository's `LICENSE.md`.
The owner ran the configurator twice; the second run differed only in choosing the unswitched IEC inlet, so its one
new file was added to the first run's set.
A `_xN` in a name is the number to print; `_1` and `_2` are two copies of the same file.

| Files | What they are |
|---|---|
| `DIN-RSP500-M4TR_1.stl`, `_2.stl` | DIN mounts for a Mean Well RSP-500 |
| `DIN-RS-25-5-Left.stl`, `DIN-RS-25-5-Rig_heatset.stl` | DIN mounts for a Mean Well RS-25-5 (5 V supply) |
| `DIN-Octopus-M3_heatset_1.stl`, `_2.stl` | DIN mounts for a BTT Octopus |
| `DIN-Pi-M2_5_1.stl`, `_2.stl` | DIN mounts for a Raspberry Pi |
| `DIN-5PL-Mosfet-M3_heatset.stl` | DIN mount named for the Ender 5 Plus MOSFET |
| `DIN-DropBracket_x4.stl` | DIN rail drop brackets |
| `Clip_Base_x4.stl`, `Clip_Top_x4.stl`, `2020_Cable_Tie_x3.stl` | Clips and cable-tie anchors |
| `skirt/5plus/SK-438-*.stl`, `SK-455-*.stl` | Skirt sections for the Ender 5 Plus frame. Two versions of the inlet section are kept: `SK-438-Left-IEC-SW.stl` for a switched IEC inlet and `SK-438-Left-IEC.stl` for an unswitched one. Print one of them |
| `skirt/SK_FT_38mm_x3.stl`, `SK_FT_38mm_PowerSW.stl` | 38 mm feet, one with a power-switch opening |
| `skirt/SK_Center_Logo_x4.stl`, `SK_CenterLogo_Inlay_x4.stl` | Skirt centre pieces and their logo inlays |
| `skirt/5plus/5Plus_Hydra_TopPanel.dxf`, `SK_5Plus_BottomPanel.dxf` | Panel outlines to cut, not print |
| `skirt/5plus/Electronics_Bay.pdf` | ZeroG's drawing of the bay |

The descriptions are read from the file names; the parts have not been opened and checked.

## Panel thickness

ZeroG does not state a thickness for the two DXF panels: not in the DXFs, not in `Electronics_Bay.pdf`, and not on
the enclosure pages of either documentation site (checked 2026-12-03). The printed parts point to 3 mm for both:

- **Bottom panel:** the skirt sections have a lip that stands 3.0 mm below the face the panel screws to (measured
  on `SK-438-Right_x2.stl`), so a 3 mm sheet sits flush. It is held by M3x8 button-head screws into heat-set
  inserts in that face, which leaves 5 mm of thread with a 3 mm sheet.
- **Top (deck) panel:** the printed filler panels that go around it in ZeroG's newer release
  (`STLs/Plus/Hydra_Deck_Panel/`) are 6 mm thick with a step at 3.0 mm.

Fabreeko's cast acrylic panel set for the Mercury One is 3 mm for the sides, door and top; its listing includes a
bottom and a deck panel without giving their thickness. Material for these two panels is not stated anywhere read.

## Printed alternatives to the panels (shelved)

On 2026-12-03 the owner decided to order the cut panel rather than print a substitute. The two designs below were
drawn that day and are kept for reference; neither was printed.

## Printed bottom panel

`bottom-panel/` is a printed replacement for the cut sheet, drawn here on 2026-12-03 because a sheet was priced at
about $65. It has not been printed or fitted.

- The panel is 530.5 x 547.5 mm, too big for one bed, so it is cut on its two centre lines into four tiles of
  265.15 x 273.65 mm. Those fit the ZeroG's own 370 mm bed; the P1S would need nine.
- The outline, the corner cut-outs for the feet and the 16 screw slots are ZeroG's, taken from
  `SK_5Plus_BottomPanel.dxf`. The panel is symmetric, so there are two shapes: print two of
  `bottom_panel_tile_A.stl` and two of `bottom_panel_tile_B.stl` (its mirror image).
- Each tile is 3 mm thick with a flange 4 mm thick and 10 mm high along its two cut edges. Neighbouring tiles
  bolt together flange to flange with M3x12 screws and nuts, three per half seam, twelve in all. The flanges
  stop 24 mm from the outer edge to stay clear of the skirt.
- Print with the outside face on the bed and the flanges up; no supports. Each tile is 233 cm3.

**Do not print it as drawn.** ZeroG's assembly CAD (read after the tiles were drawn) puts the three DIN rails
5 mm above the bottom panel, so the 10 mm flanges on the inside face would hit them. The flanges need to move to
the outside face or drop below 4.5 mm (`flange_h` in `bottom_panel.scad`). The owner also has no printer that
takes a 265 x 274 mm tile until the ZeroG runs, so the design is parked.

Files: `bottom_panel.scad` (the design), `outline.scad` (ZeroG's outline and slots as OpenSCAD data, written by
`dxf_to_scad.py` from the DXF), and the two STLs, rendered with OpenSCAD 2021.01 using `-D 'tile="A"'` and
`-D 'tile="B"'`.

## Glass deck brackets

`glass-deck/` holds brackets that carry the Ender 5 Plus's original glass bed as the top (deck) panel, in place
of the cut sheet. Drawn here on 2026-12-03; not printed or fitted. It is an original design made to dimensions
read from ZeroG's CAD, with no ZeroG geometry in it.

| File | Print | What it is |
|---|---|---|
| `glass_deck_bracket_side.stl` | 4 | Bracket for the left and right frame extrusions (60.5 mm from extrusion to glass) |
| `glass_deck_bracket_end.stl` | 4 | Bracket for the front and rear extrusions (72.5 mm) |
| `glass_deck_tab.stl` | 8 | Arrowhead turn tab that swings over the glass edge |
| `glass_deck_bracket.scad` | | The design; every dimension is a parameter |

Each bracket bolts to the top slot of a bottom extrusion with two M5 screws and reaches inward to a 12 mm ledge
the glass rests on. A shoulder locates the glass edge, and the arrowhead tab, on an M3 heat-set insert, turns over
the glass to keep it down. The M5 holes are slots, so each bracket moves 3 mm either way toward or away from the
glass. `preview.png` shows one bracket on the extrusion with the glass and tab; `assembly.png`, `assembly_top.png` and
`assembly_corner.png` show all eight in the frame, drawn by `glass_deck_assembly.scad` with the frame as plain blocks.

The shape follows ZeroG's skirt: a plate 44 mm wide at the extrusion tapering to 30 mm at the glass, a raised
rail along each edge, and chevron cut-outs pointing at the glass (two on the side bracket, three on the end one).
Brackets print flat, underside on the bed, without supports: 91.5 x 44 x 12 mm (side) and 103.5 x 44 x 12 mm (end).
A first version, a plain 30 mm bar printed on its side, was replaced the same day.

Hardware: 16 M5x10 button-head screws with washers (the heads sit over slots) and M5 T-nuts, 8 M3 x 5 x 4
heat-set inserts, 8 M3x8 screws.

Strength, calculated and not tested, for ABS or ASA: the glass weighs about 1.4 kg, so 1.7 N per bracket with all
eight carrying it and 4.6 N if only three touch. At 5 N the arm root sees about 1.4 MPa and the tip moves about
0.2 mm; a 5 kg load on a single bracket gives about 14 MPa, still under what printed ABS takes. The screws see
about 40 N between them at 5 N of load.

**The glass size is assumed, not measured:** 377 mm across, 370 mm front to back, 4 mm thick, centred in the
frame. Measure the plate and set `glass_x`, `glass_y` and `glass_t` before printing. The underside of the glass
sits 4 mm above the extrusion top, 1 mm higher than the stock deck's.

Where the brackets go, chosen to miss the DIN drop brackets, the panel magnet clips and the three Z motor mounts
in the CAD (distances are to the bracket's centre):

| Bracket | Position |
|---|---|
| Side, front pair | on the left and right extrusions, 117.5 mm back from the frame's front face |
| Side, rear pair | on the left and right extrusions, 377.5 mm back from the frame's front face |
| End, front pair | on the front extrusion, 119 mm in from the frame's left and right faces |
| End, rear pair | on the rear extrusion, 89 mm in from the frame's left and right faces |

The tightest spots are the rear pair, 5.5 mm from a magnet clip, and the front side pair, 11.5 mm from the front
Z motor mounts. Between the rear magnet clips and the rear Z motor there is no room for a 44 mm bracket, which is
why the rear pair sits out toward the corners; its ledge runs 6.5 mm past the glass corner.

Frame figures used, from `CAD/Hydra_5Plus.zip` in the Hydra repository (STEP, 2024-06-15; front is the side with
the two corner Z motors, rear the side with the centre upright):

- Frame footprint 538 x 555 mm; bottom ring of 2020 extrusion; clear opening inside it 498 x 515 mm.
- Stock deck panel 3 mm thick, its underside 3 mm above the extrusion top.
- Z motor mounts occupy the two front corners (from 189 mm off centre, 84 mm back from the front face) and the
  rear centre (from 70.5 mm forward of the rear face); the assumed glass clears them by 8.5 mm and 22 mm.
- The Hydra arms sit over the front corners and rear centre and are stopped by the motor mounts, whose tops are
  48 mm above the extrusion; the brackets reach about 13 mm above it with the tab and its screw.

Left open by this design: the 60 to 72 mm strip between the glass and the frame is not covered, so the bay is
open to anything dropped around the edge of the bed.

## Two-colour centre logo

`SK_Center_Logo_multicolor.3mf` is a Bambu Studio project for printing a skirt centre piece with the ZeroG logo
in a second colour, flush with the face. It was made here on 2026-12-03 from the two upstream centre-piece files;
it is not a ZeroG file.

How the two upstream files relate (measured from the meshes):

- `SK_Center_Logo_x4.stl` is the centre piece with the logo cut 2.05 mm deep into the face that prints against
  the bed.
- `SK_CenterLogo_Inlay_x4.stl` is one mesh holding the same piece and a second solid that fills that recess.

What was done:

- The filling solid was separated from the inlay file and saved as `SK_Center_Logo_Inlay_plug.stl`, in the
  coordinates of `SK_Center_Logo_x4.stl` so the two line up when loaded together. It is a closed solid of 576
  triangles, 1422 mm3, 0 to 2.05 mm high. Nothing was reshaped: the plug's faces are the inlay file's own.
- The project holds one object with two parts: `SK_Center_Logo_x4.stl` (unchanged) on filament 1 and the plug on
  filament 2. It was assembled with Bambu Studio 2.9.2's command line.
- Its settings are copied from `parts/zerog/hydra/hydra.3mf`: P1S with a 0.4 mm nozzle, process `Voron`, textured
  PEI plate, and `ABS (Overture) @Gru` in both filament slots, shown as black and white. The colours and the
  flushing volumes (280 mm3 each way) are placeholders: choose the real filaments before printing.

Checked by slicing the project on the command line: 100 layers, filament 2 on layers 1 to 10 only (up to 2.0 mm),
one filament change per layer over those ten, 19.7 g of filament 1 and 3.3 g of filament 2 for one piece, about
1 h 10 min. The first layer's toolpaths show the logo outline in filament 2 and everything else in filament 1.
It has not been opened in the Bambu Studio window or printed. The project holds one piece; four are needed.

## A newer release exists

ZeroG also publishes the enclosure as its own repository, https://github.com/ZeroGDesign/ElectronicEnclosure
(commit `c529448`, 2025-07-03), which is newer than the files the configurator serves.
Twenty-one of the 26 files here are identical to files there under other names. Five are not:
`Clip_Base_x4.stl`, `Clip_Top_x4.stl`, `skirt/SK_Center_Logo_x4.stl`, `skirt/SK_CenterLogo_Inlay_x4.stl` and
`skirt/5plus/Electronics_Bay.pdf`. That repository has `Magnet_Clips_x8.stl` and no clip base or top, and different
versions of the centre logo pieces and the drawing. It also has parts the configurator did not include, among them
seven filler panels under `STLs/Plus/Hydra_Deck_Panel/` and mounts for a Manta M8P. None of that is copied here.

The build pages start at https://docs.zerog.one/manual/build/electronics_enclosure/introduction, and ZeroG's print
settings are at https://docs.zerog.one/standard/print/settings (not read yet).

## Licence

Everything in this folder is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
(CC BY-NC-SA 4.0, https://creativecommons.org/licenses/by-nc-sa/4.0/), not under the GPL-3.0 that covers the rest
of this repository. The design is by ZeroG (https://zerog.one/); the configurator page and `upstream/LICENSE.md`
both state the licence. Any changed version kept here must stay under CC BY-NC-SA 4.0, credit ZeroG, and say what
was changed.
