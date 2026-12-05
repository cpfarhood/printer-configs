# RatRig V-Minion, mirror of the official parts

A copy of RatRig's published files for the V-Minion, kept here because the machine is discontinued and kevin still
needs spares. Nothing in `upstream/` has been changed. Copied 2026-12-02.

Licence: both sources are **CC BY-NC-SA 4.0** (Creative Commons Attribution-NonCommercial-ShareAlike 4.0
International), © Rat Rig. Each copy carries its upstream `LICENSE`. This differs from the GPL-3.0 that covers the
rest of this repository: these files may be shared and adapted with credit and under the same licence, not sold.

| Folder | Source | Commit |
|---|---|---|
| `upstream/V-Minion/` | https://github.com/Rat-Rig/V-Minion | `6811558` (2023-04-20, the last on `main`) |
| `upstream/RatRig-PrintedParts/` | https://github.com/Rat-Rig/RatRig-PrintedParts | `c8a6c0d` (2026-02-27) |

## What is here

`upstream/V-Minion/` is the project repository:

- `cad/printed_parts/`: STL and STEP for every printed part of the machine (31) and the electronics case (6).
- `cad/panels/`: the four electronics-case panels as DXF and STEP (metric and imperial) and STL.
- `docs/src/`: the product site's pages (printing, electronics, firmware, slicer), the parts lists
  (`bom/*.csv`, seven dated revisions; `bom/*.json` for the printed parts), the wiring diagrams for the Octopus,
  SKR 2 and SKRat boards, the dimension drawings, the magnetic sheet templates (PDF) and the print-orientation
  pictures (`assets/360/printed_parts/`, 24 views of one plate).
- `mkdocs.yml`: kept because the pages take their variables from it.

`upstream/RatRig-PrintedParts/` is the V-Minion part of RatRig's numbered parts release of 2023-06-28, STL only:

- `V-Minion-1.0/`: 33 current parts and one deprecated (`Deprecated/PP000028-shroud`).
- `Miscellaneous/`: the four shared parts the V-Minion bundle also lists (3030 end cap, spool holder, EVA shroud,
  pillow block).
- `.github/pack_definitions/v-minion_10`: which part numbers make up the machine bundle and the case bundle.

## The two sets compared

The numbered release is a re-export of the project repository's parts: every pair has the same outer dimensions.
By volume:

- Three parts differ by 1-3.5%, so something small was changed: `3030_end_cap`, `case_wire_holder`,
  `y_belt_tensioner`. What changed was not looked into.
- The rest agree within 0.1%.
- Only in the numbered release: `top_mgn12_lgx_lite` (extruder mount for the LGX Lite) and the deprecated `shroud`.
- Only in the project repository: `top_mgn12` (the original extruder mount), the panels, and all STEP files.

Which set kevin's own parts were printed from is not known.

## Left out

- From `Rat-Rig/V-Minion`: the product photos (`docs/src/assets/360/main/`, `docs/src/assets/samples/`, 31 MB) and
  the files that only build the website (`.github/`, `Dockerfile`, `docker-compose.yml`, `pyproject.toml`,
  `poetry.lock`, `.gitmodules`, `.gitignore`, the root `CNAME`). The `gh-pages` branch, which is the built site,
  was not copied.
- The Fusion 360 model of the whole machine. It exists only behind the link in `upstream/V-Minion/README.md`
  (https://a360.co/3rPymJS). It has to be downloaded by hand from that page; whether the link still works was
  not checked.
- RatRig's ready-made part packs at https://files.ratrig.com/printed_parts/, which hold the same numbered STLs.
- The rest of `RatRig-PrintedParts`, including `EVA-3.0.2/` (the generic EVA 3 toolhead set, 40 MB). The EVA parts
  the V-Minion itself uses are in both sets above.
- kevin's toolhead is not stock: `docs/kevin.md` records an EVA 3 "Squirrelbrain" mod with a Sherpa Mini. Those
  parts are not RatRig's and are not here; their source is not recorded.

## Printing

RatRig's recommendation (`upstream/V-Minion/docs/src/printed_parts.md`): 4 perimeters at 0.45 mm, 0.2-0.3 mm layers,
25% infill, no supports, in the orientation shown in `docs/src/assets/360/printed_parts/`. The parts lists give PETG
for the printed parts; RatRig sold its own bundles in ABS.
