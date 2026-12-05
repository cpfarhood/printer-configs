# DownDraft 5015 fan mounts, 38 mm outlet

Custom versions of the two part-cooling fan mounts from Voron's DownDraft toolhead
(https://github.com/VoronDesign/voron-downdraft, `STLs/Dual_5015/`, GPL-3.0, v1.0 of 2026-11-07),
changed to fit GDSTime 5015 blowers (8500 rpm) on the ZeroG rebuild.

The two `*_stock.stl` files in `source/` are byte-for-byte the upstream STLs at commit `4fac99e` (2026-12-02).
The rest of DownDraft stays upstream at that commit: the other printed parts, the Fusion/STEP CAD
(`CAD/Downdraft_Toolheads.zip`, 19 MB) and the assembly manual (`Manual/DownDraft_Assembly_Manual.pdf`, 11 MB).

| File | What it is |
|---|---|
| `5015_Fan_Mount_Left_38mm_outlet.stl` | Left mount, built by the `.scad` beside it; this version not yet printed |
| `5015_Fan_Mount_Right_38mm_outlet.stl` | Right mount, built by the `.scad` beside it; this version not yet printed or test-fitted |
| `5015_Fan_Mount_*.scad` | OpenSCAD source for each mount's latest round of changes |
| `source/` | The inputs the `.scad` files read (the left mount as printed 2026-12-02, the stock right mount, the right mount after the first edit) and the stock left mount for comparison |
| `front-mount-zerog/` | The low front mount with the ZeroG logo and the Orbits pattern, and the logo diffuser and mask to match. It has its own README |
| `front-mount-nefario/` | The same mount with a two-colour drawing of Dr. Nefario, whose goggle lenses are the lit logo, and its own diffuser and mask. It has its own README |

The relief cut and the left mount's seat move were made directly on the meshes before these files were kept here, so
the `.scad` files start from those meshes and not from the stock parts.

## Changes from stock

Both mounts:

- A sloped relief cut above the blower outlet opening, so the taller outlet of this blower fits.
- The faces the blower seats against moved 1 mm deeper, so the fan sits 1 mm lower in the toolhead.

Right mount only (`.scad`):

- The channel wall beside the outlet is back at its stock thickness; the first edit had left it one line thick.
- Two 0.27 mm slivers at the mouth are gone.
- The end of the side rail next to the screw's head pocket, left as a feather under 0.4 mm thick, is trimmed.

Left mount only (`.scad`):

- Two slivers 0.2-0.4 mm thick at the mouth (40-42 mm above the bed) are gone. On the part as printed they hang in
  the air and come out as strings.
- The wall between the screw's head pocket and the air channel was 0.2 mm thick over 30-37 mm above the bed and
  printed as a hole. A strip on the channel side makes it 1.1 mm. The channel is 0.85 mm narrower there.

## The screw beside the blower pocket

Each mount has an M3 screw next to the pocket's inner side: a 3.4 mm hole with a 5.7 mm head pocket above it, starting
30.3 mm above the bed and open to the top. With the stock seat, 0.55-0.6 mm of wall separates the head pocket from
the corner of the blower pocket. With the seat 1 mm deeper that corner lies 0.4 mm inside the head pocket, so the
two open into each other through a gap about 0.5 mm wide, on both mounts, for the full height. The gap sits behind
the blower's own outlet wall and does not open into the air channel.

No material can go there without taking room from the screw head or the blower. A right mount built on 2026-12-02
before 13:48 (`..._Right_38mm_outlet_1mm_lower.stl`) did fill it, with up to 1 mm of material inside the head pocket;
that version is wrong and a screw head will not seat in it.

Not checked on a real part: by the mesh, a square blower corner filling the pocket would overlap a 5.5 mm screw
head by about 0.3 mm. Whether the screw goes in with the blower seated depends on the blower's corner radius and
the play in the pocket.

Known leftover on the left mount: the seat face above 42 mm is up to 0.3 mm out of line from one side to the other.

## Printing

As loaded, flat face down, no supports. ABS on a Bambu P1S, textured PEI: 0.2 mm layers, 4 walls, 5 top and bottom
layers, 40% grid infill, 0.4 mm line widths; bed 100 °C, part fan 0-20%, 60% on bridges and overhangs. With the bed
at 90 °C and the fan at Bambu's ABS defaults the left mount came off the plate three times.

To rebuild a mount, from this folder: `openscad -o 5015_Fan_Mount_Right_38mm_outlet.stl --export-format binstl 5015_Fan_Mount_Right_38mm_outlet.scad`
(OpenSCAD 2021.01; the same with `Left`).
