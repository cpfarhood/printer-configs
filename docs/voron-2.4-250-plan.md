# Voron 2.4 R2, 250 mm: build plan and parts list

**Status, 2026-11-29:** this is the direction. The owner is refocusing pinky and thebrain into a teardown and a rebuild as one Voron 2.4 R2 with a 250 mm bed, buying what does not carry over. Their reasons: huge prints are not needed, the point is to have a project printer, and the 370 mm machines are unwieldy. As far as these notes know, nothing has been ordered for the frame or dismantled yet.

This plan was first written for the 300 mm size on 2026-11-25, when it was only an idea. Every size-dependent number below has been recomputed for 250 mm.

The quantities for the stock printer come from Voron's own configurator for the 250 mm specification (its formulas and base list read from vorondesign.com on 2026-11-25, evaluated for 250 mm on 2026-11-29). The "have" column comes from [thebrain.md](thebrain.md) and [pinky.md](pinky.md). Anything marked **check** has not been confirmed on the machines.

## Size

| | mm |
|---|---|
| Build volume | 250 × 250 × 230 |
| Frame outside | 410 × 410 × 430 |

The Mercury machines print 370 × 370 today. The owner's enclosed printer has a 256 mm bed, so the two would print parts of about the same size.

## Decided

All by the owner on 2026-11-29.

- **Size:** 250 mm.
- **Toolhead:** Voron Downdraft, dual 5015 variant, with an Orbiter 2 extruder. See "Toolhead" below for what that brings with it.
- **Probe:** the BTT Eddy Duo that arrived on 2026-11-28.
- **A/B drive:** all-wheel drive, with thebrain's four 0.9° motors. See "Motors".
- **Z motors:** pinky's four 1.8° motors.
- **Bed plate:** not ordered yet. An ATP5 plate had been planned for pinky at its 370 mm size; this build needs 250 × 250 mm.

## Still open

- **Which all-wheel-drive design.** A stock 2.4 has two A/B motors at the back and idlers at the front. Driving the front as well is a community modification, not part of the Voron 2.4 R2 parts set, and its own parts are not in the lists below.
- **A/B drivers.** See "Motors".
- **Eddy mount.** The Downdraft has no probe mount of its own, so the Eddy hangs off the X carriage. The mount and its offsets have not been worked out, and neither has whether the nozzle-touch Z endstop stays.
- **Hotend.** A Dragon HF was named for pinky's rebuild on 2026-11-27. Not reconfirmed for this build.
- **What has already been bought** of the Downdraft's parts.
- **Toolhead board.** The Mellow Fly SHT42 on hand bolts to the back of a NEMA17 motor, which an Orbiter 2 does not have, and the Downdraft's board mounts are for 36 mm boards and the two-part Stealthburner boards. A 36 mm board or a custom bracket is needed.
- **Toolhead wiring.** A CAN umbilical removes the X and Y cable chains and most of the high-flex wire in the list below. Assumed here.
- **Display.** KlipperScreen on an existing touchscreen in place of the Mini 12864.

## Motors

What the two machines have. The models are from comments in the config files; the owner confirmed the step angles on 2026-11-23.

| From | Qty | Model | Step angle | Rated current |
|---|---|---|---|---|
| thebrain X, Y, Z, Z1 | 4 | OMC 17HM19-2004S | 0.9° | 2.0 A |
| pinky X, Y | 2 | Fabreek Honey Badger 42HS48-25044A | 1.8° | 2.5 A |
| pinky Z, Z1 | 2 | LDO 42STH48-2504AC | 1.8° | 2.5 A |

A stock 2.4 needs two for A/B and four for Z. Voron's own list is 1.8° motors in all six places.

**Decided: all four 0.9° motors on A and B (all-wheel drive), pinky's four 1.8° motors on Z.** That uses all eight, with no spares.

Why the 0.9° motors belong on A/B and not on Z:

- **Z gains nothing from 0.9°.** Each Z motor drives its belt through an 80:16 reduction and a 20-tooth pulley: 8 mm of gantry travel per motor turn. A 1.8° motor's full step is then 0.04 mm, so a 0.2 mm layer is five whole steps; a 0.9° motor makes that 0.02 mm, which no print can show. Z also moves slowly, so neither type is short of torque there.
- **A and B are where it shows.** The belts run straight off 20-tooth pulleys, 40 mm per turn: a full step is 0.2 mm with 1.8° and 0.1 mm with 0.9°. A 0.9° motor is also about twice as stiff about its position as a 1.8° one of equal torque (source in [mercury-one-motion.md](mercury-one-motion.md)), so it follows very small moves better. On these machines thebrain (0.9°) followed Y moves down to about ±0.04 mm and pinky (1.8°) to about ±0.07 mm. That was never a controlled comparison, since the two frames have their own friction.
- **The cost of 0.9° is top speed,** because the motor steps twice as fast for the same speed and its torque falls away earlier. Two motors on each belt give that torque back. thebrain's single pair already ran clean to 400 mm/s and 10000 mm/s² on 2026-11-27, at 24 V and 1.35 A.
- **Z takes two models** (Honey Badger and LDO), but they have the same step angle and rated current, so all four share one configuration and each has its own driver.

What all-wheel drive asks for beyond the motors:

- **Driver sockets.** Four A/B and four Z motors fill all eight sockets on the Octopus V1.1. The extruder then has to run from the toolhead board.
- **Drivers.** Two TMC2240s were ordered on 2026-11-25 for a two-motor A/B. The two motors on one belt share its load, so the plan should give all four A/B motors the same driver type and settings: two more TMC2240s, or TMC2209s on all four. How many TMC2209s are on the Octopus is not recorded; with four needed for Z, **check** the count before choosing.
- **Power.** Voron's 200 W figure for the 24 V supply is for a printer with six frame motors. This build has eight. **Check** the supply's rating (already on the list below).
- **Parts.** Front motor mounts, two more motor pulleys and whatever the chosen design changes about belts and idlers.
- **Config.** A second stepper section on each of A and B (`stepper_x1`, `stepper_y1`), each with its own driver section.

## Toolhead: Voron Downdraft

From the Downdraft's own documents (github.com/VoronDesign/voron-downdraft, read 2026-11-27):

- It mounts on the CW2 carriage pattern and is listed as fitting the V2, so the standard 2.4 R2 X carriage takes it.
- Two variants: dual 4010 or dual 5015 part fans. The dual 5015 one "may incur a small loss of X travel depending on the width of the front idlers".
- Hotend fan is a 2510 axial. The Dragon SF/HF uses the "Front Mount Low" part and the hotend mount marked DRGN; the documents suggest the optional fan spacer for hotends prone to heat creep and name the Dragon HF.
- The native extruder pattern is the Orbiter v2. LGX Lite and Sherpa Mini patterns fit with a spacer.
- Board mounts exist for 36 mm boards, the two-part Stealthburner boards and older single boards; cable chain and umbilical mounts are both provided.
- Up to three neopixels: one logo, one or two at the nozzle.
- Part fans it lists for the 5015 variant include the GDStime 5015 at 8500 rpm; it advises the highest speed version available.

What it changes in this plan: the two Afterburner toolheads, their extruders and their 4010 hotend fans do not carry over, and the toolhead's own parts move to the buy list.

## What carries over

| Voron part | Qty | From | Notes |
|---|---|---|---|
| Controller with 8 stepper outputs | 1 | BTT Octopus V1.1 (STM32F446) | Eight driver sockets: four A/B and four Z fill it. The extruder runs from the toolhead board. |
| Stepper drivers | 8 | TMC2209s on the Octopus already, count not recorded; two TMC2240s ordered on 2026-11-25 | Four for Z and four alike for A/B. See "Motors". **Check** the count. |
| Raspberry Pi | 1 | Either printer's Pi 4 | One left over. |
| NEMA17 motors, A and B | 4 | thebrain: OMC 17HM19-2004S, 0.9° | All-wheel drive. See "Motors". |
| NEMA17 motors, Z | 4 | pinky: two Honey Badger 42HS48-25044A and two LDO 42STH48-2504AC, all 1.8° | See "Motors". |
| Hotend, 24 V | 1 | Either toolhead, if it is one the Downdraft has a mount for | 0.6 mm high-flow nozzle on both. Hotend model and thermistor type are not confirmed. **Check.** Otherwise the Dragon HF named for pinky. |
| Part fans, 5015 | 2 | One from each Afterburner toolhead | For the dual 5015 Downdraft. **Check** their speed; the Downdraft documents advise the fastest version. |
| CAN interface | 1 | USB CAN adapter | The Octopus can also act as the bridge. |
| Probe | 1 | BTT Eddy Duo | Replaces the inductive probe and its BAT85 diode. USB or CAN, set by a switch on the probe. Mount not worked out. |
| Z endstop | 1 | Nozzle-touch pin | Same arrangement Voron uses. Whether to keep it alongside the Eddy is not decided. |
| X and Y endstop switches | 2 | Existing switches | **Check** they are the D2F type the printed parts hold. |
| 24 V power supply | 1 | Either printer's supply | Voron specifies 200 W, because the bed is mains heated. **Check** the model and rating. |
| 5 V supply for the Pi | 1 | Existing | **Check** how the Pis are powered today. |
| Power relay | 1 | Existing GPIO relay | Optional on a Voron. |
| Display | 1 | Existing touchscreen | KlipperScreen. |
| Camera, neopixels | | Existing | Not in the Voron list. |
| GT2 20-tooth pulleys, 6 mm, 5 mm bore | 3, plus 2 for the front motors | Motor pulleys from both machines | **Check** count and bore. |
| GT2 6 mm belt, 2 × 1600 mm | 2 | thebrain's belts, new on 2026-11-24 | **Check** length; the Mercury's loops should be longer than 1600 mm and can be cut down. |
| F695 bearings | 20 | Idler stacks on both machines | **Check** type and count. |
| C13 mains cord | 1 | Existing | |

## What has to be bought

### Frame

| Part | Qty |
|---|---|
| 2020 extrusion, 370 mm, tapped ends | 10 (four X, four Y, two bed supports) |
| 2020 extrusion, 430 mm, drilled for blind joints | 4 (verticals) |
| 2020 extrusion, 350 mm | 2 (gantry Y) |
| 2020 extrusion, 330 mm | 1 (gantry X) |
| 2020 extrusion, 240 mm | 1 (cross brace) |
| DIN rail, 35 mm wide, 365 mm | 2 |
| Rubber feet | 4 |

The Ender 5 Plus frames do not supply these. Voron advises against V-slot extrusion because of how the MGN9 rails sit on it.

### Linear rails

| Part | Qty | Notes |
|---|---|---|
| MGN9H, 300 mm | 6 | Two for Y, four for Z |
| MGN12H, 300 mm | 1 | X. The Mercury machines have six MGN12H rails between them, but they carry a 370 mm bed, so expect them to be longer than 300 mm; a donor rail would have to be cut down. **Check** lengths. |

### Motion and Z drive

| Part | Qty |
|---|---|
| GT2 80-tooth pulley, 5 mm bore, 6 mm wide | 4 |
| GT2 16-tooth pulley, 5 mm bore, 6 mm wide | 4 |
| GT2 20-tooth pulley, 5 mm bore, 9 mm wide | 4 |
| GT2 20-tooth toothed idler, 9 mm wide | 4 |
| GT2 20-tooth toothed idler, 6 mm wide | 2 |
| GT2 closed belt loop, 6 mm wide, 188 mm | 4 |
| GT2 open belt, 9 mm wide, 1000 mm | 4 |
| 625 bearing | 12 |
| 5 × 60 mm shaft, D-cut | 4 |
| 5 × 35 mm shaft | 1 |

### Bed

| Part | Qty | Notes |
|---|---|---|
| Cast aluminium tooling plate (MIC6 or ATP5), 250 × 250 × 8 mm | 1 | Not ordered as of 2026-11-29. |
| Silicone mains heater with thermistor, 200 × 200 mm, 300 W | 1 | The Mercury beds are 24 V and 377 × 370 mm; they do not fit. |
| Solid-state relay (Omron G3A-210B-DC5 or equivalent) and DIN bracket | 1 | |
| Thermal fuse, 150°C | 1 | |
| Magnetic sheet, 250 × 250 mm | 1 | |
| Spring-steel sheet, 250 × 250 mm | 1 | The existing smooth and textured sheets are 377 × 370 mm. |

### Electronics and mains

| Part | Qty | Notes |
|---|---|---|
| Filtered mains inlet with fuse | 1 | 8 A fuse on 120 V mains, 4 A on 230 V |
| Rocker switch, double pole, 16 A | 1 | |
| 60 × 60 × 20 mm fan, 24 V | 3 | Electronics bay and exhaust |
| Wago 221-415 lever nuts | 3 | |
| Crimp terminals and ferrules | set | Spade, fork and ring terminals for the mains and bed wiring |
| Bed wiring connector, 3-pin | 1 pair | |
| 18 AWG and 20 AWG wire | 3 m each | |
| CAN umbilical cable | 1 | In place of the X/Y cable chains and most of the 76 m of high-flex wire in the standard list |
| Z cable chain, 10 × 15 mm, about 450 mm | 1 | Carries the A/B motor and endstop wiring up to the moving gantry; the bed does not move on a 2.4 |

### Toolhead

Quantities from the Downdraft's parts list. Anything already bought for pinky's rebuild comes off this list.

| Part | Qty | Notes |
|---|---|---|
| Orbiter 2 extruder | 1 | |
| Hotend | 1 | Dragon HF named by the owner, unless an existing hotend is reused |
| 2510 axial fan, 24 V | 1 | Hotend fan |
| 5015 blower, 24 V | 2 | Only if the two existing ones are too slow |
| Toolhead board, 36 mm, CAN | 1 | With an input the chosen probe can use, if the probe is wired through it |
| Neopixels | 3 | |
| M3 heat-set inserts | 14 | |
| M3 square nuts (DIN 562) | 6 | |
| M3 BHCS: ×6, ×8, ×12 | 4, 7, 2 | |
| M3 SHCS: ×16, ×25, ×35 | 2, 2, 2 | |
| M3×20 or M3×16 for the 5015 fans | 2 | ×20 with the fan spacer, ×16 without |

### Enclosure

| Part | Qty |
|---|---|
| Coroplast, 369 × 369 × 4 mm (deck and bottom) | 2 |
| Coroplast, 383 × 403 × 4 mm (back) | 1 |
| Clear acrylic, 383 × 403 × 3 mm (sides) | 2 |
| Clear acrylic, 191.5 × 403 × 3 mm (doors) | 2 |
| Clear acrylic, 383 × 383 × 3 mm (top) | 1 |
| 6 × 3 mm magnets | 8 |
| VHB tape, 1 mm and 3 mm foam tape | 1 each |
| Carbon filter element | 1 |

### Fasteners

Usually bought as a Voron 2.4 kit. Screws and nuts recovered from the donors are not counted.

| Part | Qty | Part | Qty |
|---|---|---|---|
| M5×40 SHCS | 22 | M3×40 SHCS | 30 |
| M5×30 BHCS | 22 | M3×30 SHCS | 25 |
| M5×16 BHCS | 35 | M3×25 SHCS | 6 |
| M5×10 BHCS | 35 | M3×20 SHCS | 22 |
| M5 hex nut | 16 | M3×16 SHCS | 20 |
| M5 post-install T-nut | 68 | M3×12 SHCS | 41 |
| M5 1 mm shim | 42 | M3×8 SHCS | 173 |
| M4×6 BHCS | 7 | M3×6 BHCS | 11 |
| M4 knurled nut | 4 | M3×10 FHCS | 4 |
| M3×50 SHCS | 2 | M3×6 FHCS | 21 |
| M3 hex nut | 6 | M3 post-install T-nut | 89 |
| M3 washer | 4 | M3 hammer-head T-nut | 60 |
| M3 heat-set insert (5 × 4 mm) | 110 | M2×10 self-tapping screw | 18 |

The M5×16, M3×8 and M3 T-nut counts include the extra screws for blind frame joints and seven 300 mm rails.

### Consumables

Thread locker, rail grease (Mobil EP1 or EP2), PTFE tube, cable ties.

### Printed parts

The Voron 2.4 R2 set without its Stealthburner toolhead, plus the Downdraft set for the chosen fan variant and hotend, in ABS or ASA, printed on the owner's enclosed printer. **Check** that the longest parts for a 250 mm build fit its bed.

## Not needed from the standard list

- Inductive probe and BAT85 diode (the Eddy Duo replaces them).
- Mini 12864 display (KlipperScreen).
- BMG extruder kit and NEMA14 motor, the hotend kit and the 4010 hotend fan (the Downdraft brings its own).
- X and Y cable chains.
- The six 17HS19-2004S motors (covered above).

## Before ordering: checks on the donors

1. Length of each MGN12H rail.
2. Model and rating of each 24 V supply, and how each Pi gets its 5 V.
3. The motor models, read from their labels: the table under "Motors" comes from config comments.
4. Hotend model and thermistor type on each toolhead, and the speed of each 5015 fan.
5. Count and type of pulleys, toothed idlers and F695 bearings.
6. Length of thebrain's new 6 mm belts.
7. How many TMC2209 drivers are on the Octopus.

## What changes in this repo if it is built

A new frame file for the 2.4 (CoreXY with two motors on each of A and B, four Z motors and `[quad_gantry_level]` in place of `[z_tilt]`), a pin map for the Octopus, and a notes page for the new printer. The macro files can carry over. The toolhead and probe files will be new: a Downdraft on a 36 mm board, and the Eddy. The OrcaSlicer presets need a 250 mm bed and a mains bed's temperatures.
