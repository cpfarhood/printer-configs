# Voron Chariot X carriage

Voron's official X carriage: a main carriage mount that slides onto an MGN12 rail carriage, a clamp, two belt
clips, a front plate the toolhead bolts to, and a choice of probe mounts. Kept here for the ZeroG rebuild, which
plans a Voron DownDraft toolhead (`../downdraft/`) and a BTT Eddy Duo probe. All of it is Voron's and unchanged.
Nothing here has been printed yet.

## What is here

| Path | Contents |
|---|---|
| `upstream/STLs/` | `main_carriage_mount.stl`, `front_plate.stl`, `[a]_belt_clip.stl`, `[a]_belt_clip_adhesion_helper.stl` |
| `upstream/STLs/carriage_clamps/` | `carriage_clamp_00i.stl` to `carriage_clamp_10i.stl`: six clamps, 0.0 to 1.0 mm interference in 0.2 mm steps |
| `upstream/STLs/probe_mounts/` | `[a]_probe_mount_eddy_current.stl`, `[a]_probe_mount_generic.stl`, `[a]_probe_mount_klicky.stl`, `[a]_probe_mount_pinda_adapter.stl` |
| `upstream/Manual/Assembly_Manual_Chariot.pdf` | Assembly manual, version 2026-10-26, 32 pages |
| `upstream/BOM.md` | Fasteners and inserts |
| `upstream/CAD/` | `chariot_assembly.step`, and under `native_assembly/` the FreeCAD assembly and three parametric probe mounts (eddy current, generic, Klicky) |
| `upstream/LICENSE`, `upstream/README.md`, `upstream/voron_chariot_1.png` | The repository's licence text, readme and picture |

## Where it comes from

https://github.com/VoronDesign/voron-chariot, GPL-3.0. `upstream/` is the whole repository at commit `958687e`
(2026-11-19), every file at its upstream path; the 24 files' git blob hashes were compared on 2026-12-04.
The STLs last changed on 2026-11-10 (`84ade58`, the two belt clip files renamed).

## What to print

One of each of the two main parts, two belt clips, one clamp and one probe mount:

- `main_carriage_mount.stl` and `front_plate.stl`.
- `[a]_belt_clip.stl`, twice. Upstream's names ended in `_x2` until the rename. `[a]_belt_clip_adhesion_helper.stl`
  is, by its name, the same clip with a helper for bed adhesion; the manual does not mention it.
- A carriage clamp. The manual says to start with the 0.4 mm one (`carriage_clamp_04i.stl`) and try the others
  against input shaper results; too much interference shows as spikes in the graphs.
- A probe mount. The manual gives the BTT Eddy its own page (page 17): two heat-set inserts in the mount and two
  M3x20 BHCS through the probe. It does not name the STL. By elimination it is `[a]_probe_mount_generic.stl`:
  the `eddy_current` mount is the one for Beacon, Cartographer and probes of that shape (page 16), and the PINDA
  adapter is a file of its own. This has not been checked against the part or the Eddy Duo.

Print settings from the manual: ABS or ASA, 0.2 mm layers, 4 walls, 0.4 mm forced line width, 5 top and bottom
layers, 40% infill. `[a]` marks accent-colour parts.

The bill of materials is short: 14 brass heat-set inserts (16 with a BTT Eddy or PINDA), M3 screws from 6 to
30 mm, one M2x10 self-tapping screw for the X endstop switch, two MakerBeam XL T-slot nuts and two M3 washers
for the belt clips, and a zip tie. See `upstream/BOM.md` for the counts.

## Not checked

- **Whether it fits the ZeroG's gantry.** The manual shows an MGN12 carriage and Voron's own belt path. The
  rail size, belt width and belt spacing of the ZeroG's X axis have not been compared with the Chariot.
- **The DownDraft on this carriage.** The manual's front plate step names Stealthburner and A4T for two of its
  screws and says other toolheads may differ; it does not mention DownDraft.
- **Probe height.** The manual says the mounts' probe heights are set for stock Voron toolheads and to check the
  clearance between nozzle and probe before homing with anything else. The parametric FreeCAD files are there
  for changing it.
