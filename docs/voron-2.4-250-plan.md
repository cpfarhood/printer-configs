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

- **Name:** Dr. Nefario. The fleet's names come from the same films: Gru (Bambu P1S), Stuart (Bambu A1 mini), kevin (V-Minion) and bob (the Voron V0).
- **Size:** 250 mm.
- **Toolhead:** Voron Downdraft, dual 5015 variant, with an Orbiter 2 extruder and a Dragon HF hotend. The owner has both. See "Toolhead" below for what that brings with it.
- **Probe:** the BTT Eddy Duo that arrived on 2026-11-28, on CAN.
- **Z endstop:** the nozzle-touch pin stays, alongside the Eddy.
- **X carriage:** Voron Chariot, with its BTT Eddy mount. See "X carriage and probe mount".
- **Toolhead board:** BTT EBB36 Gen 2, on CAN. See "Toolhead board: BTT's CAN boards compared".
- **A/B drive:** all-wheel drive, with four 0.9° OMC 17HM19-2004S motors (one from thebrain and three to buy, see "Motors"), using the aTinyShellScript v2.4 AWD design (sold as the LDO CNC AWD kit). See "Motors" and "All-wheel drive".
- **Controller:** the BTT Octopus V1.1, with one of the donors' Raspberry Pi boards as the host. The Manta M8P and CM4 Lite named here earlier in the day go to the Voron V0 instead. See "Controller".
- **Z motors:** pinky's four 1.8° motors. The owner is now leaning towards buying Galileo 2 Z drives if the build goes ahead; see "Motors".
- **Bed plate:** not ordered yet. An ATP5 plate had been planned for pinky at its 370 mm size; this build needs 250 × 250 mm.

## Still open

- **Eddy Duo's fit on the Chariot's BTT Eddy mount,** which the Chariot manual does not name, and the probe's offsets from the nozzle.
- **CAN lead from the Octopus's RJ11 socket** to the EBB adapter board, and how the Pi is powered. See "Controller" and "CAN bus".
- **Eddy Duo to toolboard cable,** and whether the Eddy Duo has a terminating resistor of its own. See "CAN bus".
- **The Dragon HF's temperature sensor type** (thermistor or PT1000), for the toolboard's config.
- **Which fans are on hand.** The owner probably has most or all of them.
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

**Changed later on 2026-11-29:** three of thebrain's four 0.9° motors go to the Voron V0's Pandora's Box conversion first, for its direct-drive Z. The owner will buy three more of the same model (about $23 each, the owner's figure) if and when this build starts. thebrain cannot print once they are out.

**Galileo 2 Z drives, the owner's leaning on 2026-11-29, not ordered.** These are LDO kits built around a 9:1 planetary gearbox, in place of the stock 80:16 belted Z drives. What is known, from KB-3D's listings read that day:

- Two versions: G2Z, and G2ZXL with more holding torque. The listings point small 2.4s at the G2Z and describe the XL as best for 300 mm and larger builds or heavier loads. This build is 250 mm.
- About $30 each on sale (regular $36.99 for the G2Z, $39.99 for the XL); four are needed.
- At 9:1 with a 20-tooth pulley a 1.8° motor's full step is about 0.022 mm, against 0.04 mm for the stock drive.
- The listing says the G2Z lets the gantry drop as much as or more than the stock drives on large printers, so it is not a fix for that.
- The kits are described as a gearbox and stepper. If the stepper is in the box, pinky's four 1.8° motors are freed, which reopens what to buy for A/B. Not confirmed, and the Galileo 2 documents have not been read for which stock Z parts drop off the buy list.

Why the 0.9° motors belong on A/B and not on Z:

- **Z gains nothing from 0.9°.** Each Z motor drives its belt through an 80:16 reduction and a 20-tooth pulley: 8 mm of gantry travel per motor turn. A 1.8° motor's full step is then 0.04 mm, so a 0.2 mm layer is five whole steps; a 0.9° motor makes that 0.02 mm, which no print can show. Z also moves slowly, so neither type is short of torque there.
- **A and B are where it shows.** The belts run straight off 20-tooth pulleys, 40 mm per turn: a full step is 0.2 mm with 1.8° and 0.1 mm with 0.9°. A 0.9° motor is also about twice as stiff about its position as a 1.8° one of equal torque (source in [mercury-one-motion.md](mercury-one-motion.md)), so it follows very small moves better. On these machines thebrain (0.9°) followed Y moves down to about ±0.04 mm and pinky (1.8°) to about ±0.07 mm. That was never a controlled comparison, since the two frames have their own friction.
- **The cost of 0.9° is top speed,** because the motor steps twice as fast for the same speed and its torque falls away earlier. Two motors on each belt give that torque back. thebrain's single pair already ran clean to 400 mm/s and 10000 mm/s² on 2026-11-27, at 24 V and 1.35 A.
- **Z takes two models** (Honey Badger and LDO), but they have the same step angle and rated current, so all four share one configuration and each has its own driver.

What all-wheel drive asks for beyond the motors:

- **Driver sockets.** Four A/B and four Z motors fill all eight sockets on the Octopus. The extruder then has to run from the toolhead board.
- **Drivers.** The two motors on one belt share its load, so all four A/B motors should have the same driver type and settings. The Octopus carries eight TMC2209s (owner, 2026-11-29): four for Z and four for A/B, with nothing to buy. thebrain ran these same motors on TMC2209s at 1.35 A. The two TMC2240s ordered on 2026-11-25 for a two-motor A/B are then spare; using them would mean buying two more.
- **Power.** Voron's 200 W figure for the 24 V supply is for a printer with six frame motors. This build has eight. **Check** the supply's rating (already on the list below).
- **Parts.** Front motor mounts, two more motor pulleys and whatever the chosen design changes about belts and idlers. See "All-wheel drive".
- **Config.** A second stepper section on each of A and B (`stepper_x1`, `stepper_y1`), each with its own driver section.

## All-wheel drive: designs found

A stock 2.4 has two A/B motors at the back and idlers at the front. Driving the front as well is a community modification. Read on 2026-11-29 from each project's own pages; none has been tried here.

| Design | What it is | Does it suit this build |
|---|---|---|
| aTinyShellScript v2.4 AWD, also sold as the LDO CNC AWD kit | Aluminium front and rear motor plates with printed parts, 6 mm belts, NEMA14 or NEMA17 front motors | It keeps the stock XY joints, so the standard carriage and the Downdraft stay. The A/B belts are replaced and their path is swapped against stock (the back-right motor takes the lower belt). Its documents say to expect to lose 25 × 25 to 40 × 40 mm of bed at each front corner with NEMA17 front motors (10 × 10 to 20 × 20 mm with NEMA14), and to set that as an exclusion zone in the slicer. |
| Monolith gantry, LDO CNC kit, 2WD or AWD | Replaces the XY joints and motor mounts with milled parts; its own belt path; 6 mm or 9/10 mm belts; "intended for standard 250-350 mm bed sizes" | The toolhead has to support Monolith's belt path, and the Downdraft is not on its list of compatible toolheads. Motors need a 5 mm shaft at least 37 mm long for its double-shear mounts. Its own documents say AWD only pays off when the frame, panels and toolhead are stiff enough, and call 2WD the safer start. |
| Fourbie (MakerBogans) | AWD with rails on top of the extrusions and a carbon tube X beam | Built around the VZ printhead's belt spacing. Not for a Downdraft. |
| Mammoth-3D AWD gantry | A full gantry | Published for 300 and 350 mm only. |

Of these, only the first keeps the Downdraft and the stock gantry parts. With thebrain's NEMA17 motors at the front it costs the two front corners of a 250 mm bed. **The owner chose it on 2026-11-29.**

Its parts list for NEMA17 motors, from its documents. How this overlaps with the stock list's idler bearings and belts has not been worked out, and its plates and printed parts are extra:

| Part | Qty |
|---|---|
| Front and rear motor plates and tensioner plates | 1 set, as the LDO CNC kit or cut from 3 mm aluminium to its drawings |
| F695-2RS bearing | 16 |
| F623-2RS bearing | 12 |
| M5×30 screw and M5 nut | 2 each |
| 20 mm M3 standoffs or machined pins | 6 |
| M3×8 screw | 12 |
| M3×30 screw | 16 |
| GT2 6 mm belt | New A/B belts; the stock lengths in this plan do not apply |
| Printed parts | From the design's `STL/NEMA17/MetalPlates` folder |

In the config it is one more stepper on each belt. Its documents say to test each with `STEPPER_BUZZ`, and to find by careful testing how large an exclusion zone each front corner needs in the slicer.

Sources: printer-docs.pages.dev/v2.4/awd, github.com/aTinyShellScript/v2.4_AWD, github.com/Monolith3D/LDO_Monolith_Gantry_Kits, github.com/Monolith3D/Toolheads_for_Monolith, github.com/MakerBogans/Fourbie, github.com/mammoth-3D/Mammoth-FDM-MODs.

## Controller: BTT Octopus V1.1

The Octopus V1.1 the owner already has runs this printer, with one of the donors' Raspberry Pi 4 boards as the host. For part of 2026-11-29 the plan used a Manta M8P V1.1 and a CM4 Lite the owner had found. The owner then gave that pair to the Pandora's Box conversion of the Voron V0 (bob, formerly slappysquirrel), a design laid out around a Manta M8P, and put the Octopus back here.

From BTT's schematic and pin-out drawing (github.com/bigtreetech/BIGTREETECH-OCTOPUS-V1.0, whose notes say the V1.0 and V1.1 schematics are the same) and Klipper's sample config for the board, read 2026-11-29:

| | Octopus V1.1 |
|---|---|
| MCU | STM32F446ZET6 with a 12 MHz crystal on BTT's schematic. Klipper's sample config says the board may carry an STM32F429 instead. **Check** the marking on the chip. |
| Motor driver sockets | 8 (Motor2 has two connectors) |
| Host link | USB-C, on PA11/PA12 |
| CAN | MCP2542 transceiver on PD0/PD1, out on the RJ11 socket |
| Heater outputs | Bed, and four heater cartridges |
| Fan outputs | Six controlled and two always on, each selectable 5, 12 or 24 V |
| Temperature inputs | Bed, four thermistors and one PT100 input |

What follows from that:

- **Host.** A separate Pi, on USB. How it is powered has not been worked out; the board has a header marked for a Raspberry Pi with 5 V, ground and a serial pair (PD5/PD6).
- **Firmware build**, from Klipper's sample config: for the STM32F446 a 32 KiB bootloader and a 12 MHz crystal, for the STM32F429 a 32 KiB bootloader and an 8 MHz crystal. USB is on PA11/PA12.
- **Pin map:** Klipper ships `generic-bigtreetech-octopus-v1.1.cfg`. Its header warns against using it on an Octopus Pro.
- **Drivers:** the eight TMC2209s already on the board stay where they are.

## X carriage and probe mount

The Downdraft has no probe mount of its own. Voron's current X carriage, the **Chariot** (github.com/VoronDesign/voron-chariot, manual dated 2026-10-26, read 2026-11-29), has:

- Toolheads attach to it "in the Stealthburner / Clockwork 2 / DownDraft style" (Voron's hardware page).
- It carries one probe mount, chosen from four printed options: Beacon or Cartographer style eddy probes, **the BTT Eddy**, Klicky, or a Pinda style probe. The BTT Eddy mount has its own page in the assembly manual and its own line in the parts list.
- It slides onto an MGN12 carriage, which is what a 2.4's X rail has.

The owner agreed to the Chariot with its BTT Eddy mount on 2026-11-29, in place of the 2.4 R2's stock X carriage. Two things are not confirmed: that the Eddy Duo has the same mounting shape as the Eddy the manual names, and the probe's offsets from the nozzle. BTT's manual says to mount an Eddy 2 to 3 mm above the nozzle tip.

**The Eddy Duo runs on CAN** (owner, 2026-11-29). Temperature compensation does not depend on the connection: BTT's manual gives it to the Eddy and the Eddy Duo and says only the Eddy Coil, the version wired to a toolhead board's I2C port, lacks it. See "CAN bus" for what the choice brings with it.

**The nozzle-touch Z endstop stays** (owner, 2026-11-29), and the Eddy does the gantry levelling and the bed mesh. Reasoning, not a measurement:

- This is the stock Voron arrangement: the pin sets where the nozzle is, the probe only compares one point of the bed with another. An inductive probe's reading drifts with temperature, and an eddy probe is the same kind of sensor.
- With the pin setting Z, first-layer height does not depend on the Eddy's temperature calibration, and a nozzle change needs no new offset because the nozzle itself touches the pin.
- It costs the parts already in the stock list (a switch and a pin) and needs a clean nozzle when homing.
- The Eddy can also home Z by itself, which BTT's manual describes. Both can be tried on the finished printer and compared by how much the first layer varies from start to start.

This is not the arrangement that gave thebrain its start-to-start scatter. That came from a chain of three things (a dockable switch probe, the pin, and a calculated offset between them); here the nozzle homes on the pin directly.

## CAN bus

The owner's choices on 2026-11-29: the bus runs from the controller itself, and the Eddy Duo is cabled to the toolhead. Both are supported by the boards. Nothing here has been wired yet.

```
Octopus V1.1  ──CAN pair──  EBB adapter board  ──power + CAN cable──  EBB36 Gen 2  ──passthrough port──  Eddy Duo
  (bridge,                   (24 V in)                                 (120 Ω on)                         (switch at CAN)
   terminator fixed)
```

**Octopus end.** From BTT's schematic: an MCP2542 CAN transceiver on PD0 (receive) and PD1 (transmit), with the CAN pair on the board's RJ11 socket. Two 59 Ω resistors sit across the pair as a terminator. They are soldered in, with no jumper, so the Octopus has to be at one end of the bus, which it is here. Klipper's build options offer "USB to CAN bus bridge" with CAN on PD0/PD1 for both chips the board may carry. From Klipper's CAN documentation, bridge mode means:

- The host sees the Octopus as a CAN adapter (`can0`). The Octopus's own MCU is then configured by `canbus_uuid`, not by a serial path.
- The Octopus has to be connected to the Pi by USB, not by the serial header.
- `can0` needs an interface file with `allow-hotplug`, so it comes back after a firmware restart.
- The bus speed is set when the firmware is built. Klipper recommends 1000000 in this mode.
- It needs a working bus with at least one other device and both terminators in place, or even the Octopus itself can show sporadic errors.

The lead from the Octopus needs an RJ11 plug. BTT's pin-out drawing marks which contacts are CAN H and CAN L; **check** them with a meter against the transceiver before connecting anything.

**Toolhead board.** From the EBB36 Gen 2 manual (BTT wiki, manual v1.1 of October 2025):

- It comes with a small adapter board that sits in the electronics bay and must not be bypassed, because part of the board's protection lives on it. 24 V goes into the adapter's input terminals, which are fused; the CAN pair from the Octopus goes into its 2-pin connector marked H and L; one supplied cable then carries 24 V and CAN from the adapter's combined port up to the toolboard's XT30-style input.
- A jumper on the toolboard selects CAN, and a second jumper switches in its 120 Ω terminator.
- It has a passthrough port that follows the same selection. In CAN mode its four pins are 5 V, CAN L, CAN H and GND.

**Eddy Duo.** BTT's Eddy manual has a wiring diagram for an Eddy Duo on an (older) EBB36 over CAN: the probe's four pins are 5 V, CAN L, CAN H and GND, with the probe's switch at CAN. The Gen 2's passthrough port supplies exactly those four on one connector, so the probe plugs into the toolboard and needs no cable of its own down the umbilical. Not confirmed: the passthrough port's connector type, and whether a ready-made cable fits between it and the probe's 1.5 mm pitch connector. A short cable may have to be made, checking each pin against both boards' markings.

**Termination.** Klipper's documentation asks for exactly two 120 Ω resistors, one at each end. Here that is the Octopus's fixed pair (118 Ω) and the EBB36's 120 Ω jumper, with the Eddy on a short branch off the toolboard. The check, from the same documentation: with the printer off, a meter across CAN H and CAN L should read about 60 Ω. Whether the Eddy Duo carries a terminator of its own is not known; a reading near 40 Ω would say it does.

**Speed.** All three are built for 1000000: the Octopus in bridge mode, the EBB36 (CAN on PB12/PB13) and the Eddy Duo. The Eddy's CAN firmware is a separate build (RP2040, flash chip `GENERIC_03H` with `CLKDIV 4`), and BTT says to flash it while the probe is still in USB mode and then move its switch to CAN, so the probe needs a USB connection once.

Other facts from BTT's Eddy manual: the probe runs on 5 V, and its rated ambient temperature is 60°C or less.

The USB CAN adapter and the Fly SHT42 from the donors are not needed.

## Toolhead board: BTT's CAN boards compared

From BTT's board repository (github.com/bigtreetech/EBB, its README and sample configs, read 2026-11-29). The Downdraft has mounts for 36 mm boards and for the two-part Stealthburner boards. How each board sits in those mounts was not checked, and neither were price and availability.

| | EBB36 V1.2 | EBB36 Gen 2 | EBB SB2209 (RP2040) | EBB SB2240/2209 V1.0 |
|---|---|---|---|---|
| Shape | 36 mm | 36 mm | Two-part Stealthburner | Two-part Stealthburner |
| MCU | STM32G0B1 | STM32G0B1 | RP2040 | STM32G0B1 |
| Extruder driver | TMC2209 | TMC2209 | TMC2209 | TMC2209 or TMC2240, by version |
| Accelerometer | ADXL345 | LIS2DW | ADXL345 | ADXL345 |
| Fan outputs | 2 | 2, and a third with a tachometer input | 2, and a 4-wire fan with tachometer | 2, and a 4-wire fan |
| Hotend heater | 5 A | Not read | Not read | 5 A |
| Hotend sensor | Thermistor or PT1000; PT100 on the MAX31865 version | Thermistor in the sample config | Thermistor, or MAX31865 | Thermistor or PT1000, and MAX31865 |
| Board temperature sensor | No | Yes | Yes | Not read |
| Neopixel output | Yes | Yes | Yes | Yes |
| Endstop and probe inputs | Yes | Yes | Yes | Yes |

What this toolhead needs from the board: an extruder driver for the Orbiter 2, a hotend heater output and sensor input for the Dragon HF, two fan outputs (the two 5015s share one, the 2510 takes the other), a neopixel output for three LEDs, an input for the X endstop, and an accelerometer. All four provide that. The Eddy Duo has its own connection and needs nothing from the board.

**The owner chose the EBB36 Gen 2 on 2026-11-29.** A single 36 mm board is the simpler fit behind an Orbiter 2 than a two-part board laid out for the Stealthburner. From BTT's sample config for it: the firmware is built for the STM32G0B1 with an 8 MHz crystal and CAN on PB12/PB13, and its accelerometer is a LIS2DW, so the config uses `[lis2dw]` where the other printers use `[adxl345]`. From the Gen 2 manual (BTT wiki, read 2026-11-29):

| | EBB36 Gen 2 |
|---|---|
| Supply | 24 to 28 V, through its adapter board |
| Hotend heater | 120 W (24 V, 5 A), screw terminals; the manual says not to tin the wire ends |
| Hotend sensor | NTC thermistor or PT1000, with a 2.2 kΩ pull-up |
| Extruder driver | TMC2209, with a thermistor under it for the driver's temperature |
| Fans | FAN0 and FAN1 are 2-pin, FAN2 is 3-pin with a tachometer input. Each is set to 5 V or 24 V by jumper. |
| Fan current | The specification table says 1 A in total; a note at the end says 1 A each at 24 V. Take 1 A in total until that is cleared up. |
| Switch inputs | Two, labelled Filament and Endstop |
| Other | RGB output for neopixels, a probe port, an I²C port, a LIS2DW accelerometer |
| Chamber temperature | Tested to 75°C; a fan on the board is recommended above 60°C |
| Firmware | STM32G0B1, 8 MHz crystal, CAN on PB12/PB13; no bootloader, or an 8 KiB one if Katapult is used |

Proposed use of its ports on the Downdraft: FAN0 for the two 5015 part fans together, FAN2 for the 2510 hotend fan (its tachometer lets the firmware notice a stalled fan, if the fan has the third wire), the heater terminals and sensor input for the Dragon HF, RGB for the three neopixels, Endstop for the X endstop, the motor connector for the Orbiter 2, and the passthrough port for the Eddy Duo.

The board expects to be grounded to a motor's metal body through its mounting holes. On a Downdraft it sits on a printed mount, so the manual's alternative applies: a wire from a mounting hole to the extruder motor's body.

## Toolhead: Voron Downdraft

From the Downdraft's own documents (github.com/VoronDesign/voron-downdraft, read 2026-11-27):

- It mounts on the CW2 carriage pattern and is listed as fitting the V2.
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
| Controller with 8 stepper outputs | 1 | BTT Octopus V1.1 | Eight driver sockets: four A/B and four Z fill it. The extruder runs from the toolhead board. |
| Stepper drivers | 8 | The eight TMC2209s on the Octopus | Four for Z and four for A/B. See "Motors". The two TMC2240s ordered on 2026-11-25 are spare. |
| Host | 1 | One of the donors' Raspberry Pi 4 boards | On USB to the Octopus. The other is left over. |
| NEMA17 motors, A and B | 1 of 4 | thebrain: OMC 17HM19-2004S, 0.9° | All-wheel drive. The other three are on the buy list. See "Motors". |
| NEMA17 motors, Z | 4 | pinky: two Honey Badger 42HS48-25044A and two LDO 42STH48-2504AC, all 1.8° | See "Motors". |
| Fans | | The owner's stock; "most if not all" are probably on hand | Two 5015 blowers and one 2510 for the Downdraft, three 60 mm for the electronics bay and exhaust. **Check** the 5015s' speed; the Downdraft documents advise the fastest version. |
| CAN interface | 1 | The Octopus itself, as a USB to CAN bridge | See "CAN bus". The donors' USB CAN adapter is left over. |
| Probe | 1 | BTT Eddy Duo | Replaces the inductive probe and its BAT85 diode. On CAN, set by a switch on the probe. Mount: see "X carriage and probe mount". |
| Extruder | 1 | The owner's Orbiter 2 | |
| Hotend | 1 | The owner's Dragon HF | |
| Z endstop | 1 | Nozzle-touch pin | Same arrangement Voron uses. Stays alongside the Eddy. |
| X and Y endstop switches | 2 | Existing switches | **Check** they are the D2F type the printed parts hold. |
| 24 V power supply | 1 | Either printer's supply | Voron specifies 200 W, because the bed is mains heated. **Check** the model and rating. |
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
| NEMA17 motor, OMC 17HM19-2004S, 0.9° | 3 | Replaces the three of thebrain's that go to the Voron V0. See "Motors". |
| Filtered mains inlet with fuse | 1 | 8 A fuse on 120 V mains, 4 A on 230 V |
| Rocker switch, double pole, 16 A | 1 | |
| 60 × 60 × 20 mm fan, 24 V | 3 | Electronics bay and exhaust |
| Wago 221-415 lever nuts | 3 | |
| Crimp terminals and ferrules | set | Spade, fork and ring terminals for the mains and bed wiring |
| Bed wiring connector, 3-pin | 1 pair | |
| 18 AWG and 20 AWG wire | 3 m each | |
| CAN umbilical cable | 1 | In place of the X/Y cable chains and most of the 76 m of high-flex wire in the standard list. The EBB36 Gen 2's manual describes a supplied power and CAN cable; **check** its length against the run from the electronics bay to the toolhead. |
| Z cable chain, 10 × 15 mm, about 450 mm | 1 | Carries the A/B motor and endstop wiring up to the moving gantry; the bed does not move on a 2.4 |

### Toolhead

Quantities from the Downdraft's parts list. Anything already bought for pinky's rebuild comes off this list.

| Part | Qty | Notes |
|---|---|---|
| 2510 axial fan, 24 V | 1 | Hotend fan |
| 5015 blower, 24 V | 2 | Only if the two existing ones are too slow |
| BTT EBB36 Gen 2 | 1 | With its adapter board and cable |
| Neopixels | 3 | |
| M3 heat-set inserts | 14 | |
| M3 square nuts (DIN 562) | 6 | |
| M3 BHCS: ×6, ×8, ×12 | 4, 7, 2 | |
| M3 SHCS: ×16, ×25, ×35 | 2, 2, 2 | |
| M3×20 or M3×16 for the 5015 fans | 2 | ×20 with the fan spacer, ×16 without |

### X carriage

The Chariot's own parts list, with the BTT Eddy mount:

| Part | Qty |
|---|---|
| M3 heat-set inserts | 16 |
| M2×10 self-tapping SHCS | 1 |
| M3×6 BHCS | 2 |
| M3×8 BHCS | 4 |
| M3×8 SHCS | 8 |
| M3×16 SHCS | 4 |
| M3×20 BHCS | 2 |
| M3×30 SHCS | 2 |
| Makerbeam XL T-slot nut | 2 |
| M3 washer | 2 |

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

The Voron 2.4 R2 set without its Stealthburner toolhead and X carriage, plus the Chariot carriage with its BTT Eddy mount, the Downdraft set for the dual 5015 variant and the Dragon hotend, and the all-wheel-drive design's printed parts, in ABS or ASA, printed on the owner's enclosed printer. **Check** that the longest parts for a 250 mm build fit its bed.

## Not needed from the standard list

- Inductive probe and BAT85 diode (the Eddy Duo replaces them).
- Mini 12864 display (KlipperScreen).
- BMG extruder kit and NEMA14 motor, the hotend kit and the 4010 hotend fan (the Downdraft brings its own).
- X and Y cable chains.
- The six 17HS19-2004S motors (covered above).

## Before ordering: checks on the donors

1. Length of each MGN12H rail.
2. Model and rating of each 24 V supply.
3. The motor models, read from their labels: the table under "Motors" comes from config comments.
4. The Dragon HF's temperature sensor type, and the speed of each 5015 fan.
5. Count and type of pulleys, toothed idlers and F695 bearings.
6. Length of thebrain's new 6 mm belts.
7. The chip marking on the Octopus (STM32F446 or STM32F429), which sets the firmware build.

## What changes in this repo if it is built

A new frame file for the 2.4 (CoreXY with two motors on each of A and B, four Z motors and `[quad_gantry_level]` in place of `[z_tilt]`), a pin map for the Octopus V1.1 (from Klipper's sample for the board) and its firmware build settings, and a notes page for the new printer. The macro files can carry over. The toolhead and probe files will be new: a Downdraft on an EBB36 Gen 2, and the Eddy. The OrcaSlicer presets need a 250 mm bed and a mains bed's temperatures.
