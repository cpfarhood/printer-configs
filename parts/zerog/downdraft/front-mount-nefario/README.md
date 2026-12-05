# DownDraft 5015 low front mount, Dr. Nefario version

Voron DownDraft's low front mount for the dual-5015 toolhead with Dr. Nefario drawn on it in two colours. The
lit logo is the pair of lenses in his goggles. Made on 2026-12-04; a first set without the character on it
(three patterns round a bare pair of goggles) was dropped the same day. Nothing here has been printed or fitted yet.

![The drawing as seen from the front](preview.png)

## What is here

| File | What it is |
|---|---|
| `[a]_5015_Front_Mount_Low_Nefario.3mf` | Front mount with the drawing: two bodies, `Main` and `Inlay` |
| `[c]_LED_Diffuser_Nefario.stl` | Logo diffuser with two round ribs, for a clear or natural filament |
| `[o]_LED_Diffuser_Mask_Nefario.stl` | Diffuser mask with one opening for that diffuser, for an opaque filament |
| `front_mount_nefario.py` | Builds all of the above, and `preview.png` |

The diffuser and mask replace Voron's `[c]_LED_Diffuser.stl` and `[o]_LED_Diffuser_Mask.stl`; the stock
diffuser's bars do not fit the new cuts. The LED carrier behind them is unchanged.

## Where it comes from

Voron DownDraft, https://github.com/VoronDesign/voron-downdraft, GPL-3.0. The script here reads the unchanged
Voron files kept in `../front-mount-zerog/upstream/` (commit `1115c4d`) and uses that folder's build script for
everything the two versions share; `../front-mount-zerog/README.md` has the details of both.

Dr. Nefario is the inventor in the Despicable Me films, which are Illumination's and Universal's. The drawing
was made for this part, from memory of the character and without a reference picture; no film artwork is
copied into it. See the licence note at the end.

## What was changed

Front mount, starting from Voron's Hex pattern model with its pattern filled back in:

- The three bars of the Voron logo are filled, from the face to the floor of the diffuser pocket behind it.
- Two round lenses are cut through in the same place: 5.6 mm across, 6.8 mm apart centre to centre, which
  leaves 1.2 mm of the mount between them. They are about the largest pair the diffuser pocket allows. The cuts
  have a 0.2 mm chamfer on the pocket side.
- The drawing, made for a white mount with a black inlay. The plate is his lab coat and the fan opening sits
  in his chest:
  - his head between the two upper screw holes, 21 mm tall: bald, two lines on the forehead, three wisps of
    hair a side, ears, a long nose and a small smile. The goggle frames are 1.3 mm wide and run right up to
    the lens cuts;
  - hunched shoulders that start above his chin, a collar open down to the fan opening, and three buttons
    down one side;
  - arms down both sides of the plate, ending in long gloves in one solid colour;
  - boots, which are the plate's two legs.
- The drawing stops 0.9 mm short of the plate's edge and is 0.6 mm deep: three 0.2 mm layers (upstream's
  patterns are 0.4 mm).
- Slivers of the main colour under 0.6 mm wide between lines were made part of the inlay.

Everything else on the mount is as in Voron's pattern models: outline, screw holes, fan opening, the back.

Diffuser: Voron's base, and in place of the logo bars a 1.2 mm step that fills the mask's opening, with two round
ribs on it, 5.4 mm across and 0.8 mm tall, which reach 0.8 mm into the lens cuts, as Voron's bars do.

Mask: Voron's, with its three logo openings filled and one opening for the step cut in the floor.

Clearances are those of the ZeroG version: 0.1 mm a side between the ribs and the cuts, 0.15 mm a side between
the step and the mask's opening.

## Things to know

- **Line widths.** The head's outline is 0.9 mm, the coat's lines 0.8 mm, the nose and mouth 0.7 mm, the
  forehead lines 0.6 mm and the fold inside each ear 0.5 mm. The buttons are 1.7 mm across. The face is the
  part that asks most of the first layer.
- **A white mount may glow.** The mask keeps the LED's light to the lenses, but the mount is 3.1 mm of the
  main colour in front of the pocket, and how much light a white filament lets through there is not known.
  The black frames cover the 1.3 mm next to each lens for the first 0.6 mm only.
- **Other colours.** Any light main colour with a dark inlay reads the same way. With the two swapped the
  gloves, boots and goggles come out light on a dark coat.
- **The plain upstream STL is not the same part as the pattern models**, as for the ZeroG version: it has four
  small tabs inside the fan opening that the pattern models, and this file, do not have.
- **Which way up:** on the toolhead his head is at the top and the two legs point down beside the nozzle.

## Printing

Not printed yet. As upstream: face down as loaded, no supports.

- Two colours: load the `.3mf`, answer yes when the slicer asks whether to load it as one object with several parts,
  and give `Inlay` the second filament. Only the first three 0.2 mm layers use it.
- One colour: delete or hide `Inlay` and print `Main`; the drawing is then a 0.6 mm recess.
- Diffuser and mask: as loaded, flat face down.

## Checked

By the meshes, not on parts:

- Every output is a closed solid. `Main` and `Inlay` do not overlap and together make the mount without a drawing.
- With the diffuser and mask moved to where they sit in the pocket, neither overlaps the front mount or the other.
  The two files are the same as in the first set, byte for byte.
- The mount slices in OrcaSlicer 2.5.2 without warnings (195 layers at 0.15 mm), as the diffuser and mask did
  earlier the same day. That was with one filament, so the two-colour load in the slicer is not proven.

## Rebuilding

`pip install numpy shapely manifold3d pillow`, then `python front_mount_nefario.py` in this folder; it needs
`../front-mount-zerog/` beside it. Built with Python 3.14, numpy 2.5.5, shapely 2.2.0, manifold3d 3.5.5 and
pillow 13.0.0; a second run gives byte-identical files.

## Licence

The mount, diffuser, mask and script are changed versions of Voron DownDraft parts and are GPL-3.0, as it is.
The character is not covered by that: Dr. Nefario belongs to the films' owners, and this is an unlicensed fan
drawing for one printer. Whether it can be published as it is, is not settled.
