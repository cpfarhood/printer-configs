# kevin

RatRig V-Minion, cartesian. Named `hellonurse` until 2026-11-28; the files were `printer-hellonurse.cfg`, `toolhead-hellonurse.cfg` and `docs/hellonurse.md`, and older commits and pull requests use that name.

**The wiring and pin tables here were first read from the config files, their history and BigTreeTech's documents.** On 2026-11-28 the owner wired the machine to a new host and it was brought up the same day: Klipper connects, all three axes home, both heaters are tuned and a test run passed (see "Bring-up results"). It has not printed yet; the probe's Z offset is still a placeholder.

## Hardware, per config

| Part | What the config says |
|---|---|
| Mainboard | BTT SKR Mini E3 V3.0: the owner said so on 2026-11-28 and the board's own boot message confirmed it the same day. The config has swapped boards before: it used this board's pins until 2024-02-04, was converted that day to a BTT SKR Pico (RP2040 `gpioNN` pins) and tuned on it for ten days, and was converted back on 2026-11-28 without a machine to test on. |
| Host link | Pi UART (`/dev/ttyAMA0`, 250000 baud) through the board's TFT header |
| Toolhead | EVA3 "Squirrelbrain" mod, Sherpa Mini extruder, CHC V6 hotend, 0.3 mm nozzle (0.4 mm until 2026-12-03) |
| Probe | BLTouch, also used as the Z endstop |
| X/Y homing | Sensorless (TMC2209 virtual endstops), 40 mm/s |
| Motors | X, Y and Z: OMC 17HM15-0904S (0.9°) per the config comments. Z is belted: 16-tooth pulley driving an 80-tooth one, 8 mm of travel per motor turn. |
| Drivers | TMC2209, 0.6 A on X/Y/Z, 0.85 A on the extruder |
| Accelerometers | Two BTT ADXL345 V2.0 boards, one on the toolhead and one on the bed, on USB to the Pi. Only the toolhead one is in the config, and only one can be plugged in at a time until a second cable is fitted (see "Accelerometers and input shaper") |
| Extras | Filament switch sensor, filament unload button, 14-LED neopixel strip with LED effects |

## Wiring, per config

Where each cable goes on an SKR Mini E3 V3.0 for the config as it stands. Connector names are the ones on BigTreeTech's pin diagram for the board.

| Device | Connector | Pin in the config |
|---|---|---|
| Power supply | POWER (12/24V, GND) | |
| X motor | XM | `PB13` step, `PB12` dir, `PB14` enable |
| Y motor | YM | `PB10`, `PB2`, `PB11` |
| Z motor | ZAM or ZBM (one driver feeds both) | `PB0`, `PC5`, `PB1` |
| Extruder motor | EM | `PB3`, `PB4`, `PD1` |
| Hotend heater | E0 screw terminals | `PC8` |
| Hotend thermistor | TH0 | `PA0` |
| Bed heater | HB screw terminals | `PC9` |
| Bed thermistor | THB | `PC4` |
| Part cooling fan | FAN0 | `PC6` |
| Hotend (heatbreak) fan | FAN1 | `PC7` |
| Electronics fan | FAN2 | `PB15` |
| BLTouch, all five wires | Z-PROBE (PC14, GND, PA1, PWR, GND) | `PC14` trigger, `PA1` control |
| LED strip, 14 LEDs | Neopixel1 (GND, PA8, PWR) | `PA8` |
| Filament sensor, filament-sense wire | Raspberry Pi header, GPIO6 (pin 31) | `rpi:gpio6` |
| Filament sensor, unload-button wire | Raspberry Pi header, GPIO5 (pin 29) | Moonraker `[button filament_unload]`, in the Moonraker config repository (Klipper's `rpi:gpio5` until 2026-11-30) |
| Filament sensor, power and ground | Raspberry Pi header, 3.3V (pin 1 or 17) and GND (pin 30 or 34) | |
| Power relay, signal wire | Raspberry Pi header, GPIO27 (pin 13) | Moonraker `[power printer]`, in the Moonraker config repository |

- **X and Y home without switches.** The config reads the drivers' stall signal on `PC0` and `PC1`, the X-STOP and Y-STOP pins. That needs the jumpers fitted on X-DIAG and Y-DIAG and nothing plugged into X-STOP or Y-STOP.
- **The BLTouch uses the board's Z-PROBE connector for all five wires.** In the order BigTreeTech's diagram lists the pins, from the end nearest the Neopixel connector: `PC14` white (trigger), GND black, `PA1` yellow (control; orange on some probes), PWR red (5 V), GND brown. For a few hours on 2026-11-28 the trigger pair sat on E0-STOP (`PC15`) because its lead ended in a 3-pin plug; with the wires split that way the probe did not answer its control commands, and the owner re-pinned everything into the one connector. Until 2024-02-04 the config read the trigger on Z-STOP (`PC2`).
- **Check the Z-PROBE pin order against the board before powering up**: red on PWR, brown and black on the two GND pins. A BLTouch with power lights up and cycles its pin twice when the board is switched on, whatever the signal wires are doing.
- **5 V for the BLTouch, TFT header and LED strip** comes through a jumper that selects the on-board 5 V supply or an external module. It has to be fitted for the probe and LEDs to have power.
- **Fans run at the supply voltage.** Which supply this machine has is not recorded. The part fan and heatbreak fan plugs were found swapped on 2026-11-28 (heatbreak fan on FAN0) and were put right; with them swapped the heatbreak fan only runs when a print asks for part cooling.
- **The filament sensor is an Orbiter filament sensor with four wires:** ground, 3.3 V, filament sense and unload button (its config file in this repository's history is the Orbiter sensor's, v2.2.04). Both signals are on the Pi's own pins: Klipper reads filament sense through the host MCU service (`[mcu rpi]` in `printer-common.cfg`), and since 2026-11-30 Moonraker reads the button (see "Filament button" under Host). So the sensor must be powered from the Pi's 3.3 V pin, not 5 V: the Pi's inputs are not 5 V tolerant. Before February 2024 the signals were on the board's I/O header (`PD4`, `PD5`), which has no power pins. The owner's harness is red, blue, green and yellow. The designer's page (orbiterprojects.com, read 2026-11-28) gives blue as ground, red as 3.3 V, green as filament sense and yellow as unload, so green goes to GPIO6 and yellow to GPIO5. That page also says 3.3 V is the recommended supply and advises against inputs pulled up to 5 V. Not yet checked against the sensor board itself.
- **The printer's power is switched by a relay driven from the Pi** (GPIO27, with GPIO17 as a commented-out earlier choice, in the Moonraker config last edited 2024-10-14). The owner found one wire running to the relay on 2026-11-28: that is the signal. The relay needs its own supply and a ground shared with the Pi, and the Pi has to stay powered while the printer is off, so it cannot be fed from the mainboard. Which relay it is has not been recorded; a Pi pin can drive a relay module's input but not a bare relay coil.

### Raspberry Pi link

The config talks to the board over the Pi's serial pins, not USB. On this board that is the TFT header, whose pins read RST, RX2, TX2, GND, +5V:

| TFT header pin | Pi header pin |
|---|---|
| RX2 (board receive) | 8 (GPIO14, Pi transmit) |
| TX2 (board transmit) | 10 (GPIO15, Pi receive) |
| GND | 6 (GND) |
| RST | not connected |

The +5V pin could feed the Pi through header pin 2 or 4, but how much current the board's 5 V supply can give is not stated in the documents read, so the safe arrangement is the Pi on its own 5 V supply with only the three wires above. Never feed the Pi from both. A Pi Zero 2 has the same header as the larger boards, though it is often sold without the pins soldered in. The board also has a micro-USB port that can carry the link instead; the config would then need the board's USB serial path.

On the Pi: remove `console=serial0,115200` from `cmdline.txt`, move Bluetooth off the main serial port with the `miniuart-bt` overlay (`pi3-miniuart-bt` on older releases) in `config.txt`, and use `serial: /dev/ttyAMA0` with `restart_method: command`, which the config already has. The firmware is built for the STM32G0B1 with an 8 KiB bootloader and serial on USART2 (PA3/PA2) at 250000 baud, copied to an SD card as `firmware.bin` and loaded by restarting the board with the card in; `make flash` does not work on this board. pinky runs the same board the same way at 500000 baud.

Sources, read 2026-11-28: BigTreeTech's `BTT E3 SKR MINI V3.0_PIN.pdf` and V3.0 user manual, Klipper's `generic-bigtreetech-skr-mini-e3-v3.0.cfg`, and this repository's history of the file.

## Sensorless homing

X and Y home on the TMC2209 stall signal at 40 mm/s with no retract. Measured on 2026-11-28 on this board at 0.6 A, by homing from 30 mm away and counting how far the motor was driven before the signal fired (the difference from 30 mm is how far it ground against the end; one skipped step of these 0.9° motors is 0.4 mm):

| `driver_SGTHRS` | X | Y |
|---|---|---|
| 165 and above | fires within 1 to 2 mm of starting | fires within 1 to 2 mm of starting |
| 162 | fired early once, mid-travel | not tried |
| 160 | not tried | homes, 0.3 mm over |
| 150 to 159 | homes, 0 to 0.6 mm over | homes, 0.1 to 0.4 mm over |
| 140 to 147 | homes, 0.4 mm over | homes, 0.4 mm over |
| 135 to 138 | 0.8 mm over; the owner heard about three skips at 135 | 1.2 mm over |
| 130 | not tried | 1.6 mm over |

- **X is set to 150** (was 135, tuned on the other board). Eight homes at 150, three of them from 150 mm away, all finished within 0.4 mm with no early trigger.
- **Y stays at 145.** Five homes, two from 150 mm away, each 0.4 mm over.
- The usable window is about 20 counts wide on both axes. If homing starts stopping short or grinding again, repeat the sweep: `~/sg_sweep.py <x|y> <distance> <values...>` on the host sets each value live with `SET_TMC_FIELD`, homes, and prints the distance driven. It suppresses the `safe_z_home` lift, so Z does not move.
- **A home sent within a second of a move on the same axis ends at once, without moving.** Klipper then takes the axis to be at its end wherever it is. Measured on X at threshold 150 after a 100 mm/s move: 3 of 3 homes false with a pause of 0, 250 or 500 ms, none of 3 with 1000 or 2000 ms. The threshold makes no difference (false at 130, 135, 140, 145 and 150), nor does the speed of the move before (false after 20 mm/s), and Y does the same. Three of these in a row walked X 90 mm at a time into its left end during testing.
- **`[gcode_macro G28]` in `printer-kevin.cfg` therefore waits 2 s before every home.** With it loaded, five `G28 X Y` sent straight after a 100 mm/s move all reached the ends, and so did a full `G28` straight after a 200 mm/s move. The check is `~/sg_aftermove.py` on the host; it only shows the fault with the macro removed.
- Both ends were confirmed only by the owner's report that X reached its end. Which physical end each axis homes to has not been written down.


## Limits and geometry

| Setting | Value |
|---|---|
| Travel | X -4…180, Y -6…185, Z -5…180 |
| Speed / accel | 300 mm/s, 5000 mm/s² since 2026-11-28 (200 and 2000 before), the highest level the ladder that day ran clean. X and Y have input shapers since 2026-12-06 (see "Accelerometers and input shaper"); the slicer profile decides how much of this is used. Homing still runs at 2000 mm/s²: the `G28` wrapper sets that for the duration, because the stall thresholds were tuned there. |
| Bed mesh | 35,5 → 175,160 |
| Hotend `max_temp` | 275°C (Generic 3950) |
| Bed `max_temp` | 130°C |

## Config files

- `printer-kevin.cfg`: frame and machine in one file, including its own `_Printer_Variables`.
- `toolhead-kevin.cfg`

The host's `printer.cfg` includes, in order:

1. `printer-common.cfg`
2. `printer-kevin.cfg`
3. `toolhead-kevin.cfg`
4. `mainsail.cfg`
5. `macros-common.cfg`, `macro-test_speed.cfg`, `macro-heat_soak.cfg`, `macro-wipe_line.cfg`, `macros-lazy_homing.cfg`, `macros-printer_power.cfg`
6. `moonraker_obico_macros.cfg`, added by the Obico installer on 2026-11-29 (see "Host")

Nothing else is in it apart from the `SAVE_CONFIG` block. The bring-up block it carried on 2026-11-28 (startup switched off, placeholder PID values and Z offset) was removed the same day once the config and `SAVE_CONFIG` held the real values.


## Bring-up results, 2026-11-28

Everything below was measured from the host. The owner was at the machine and confirmed by eye what is marked so.

| Test | Result |
|---|---|
| Hotend PID at 200°C | Kp 17.623, Ki 1.130, Kd 68.730 |
| Bed PID at 60°C | Kp 59.906, Ki 1.536, Kd 584.086. The bed goes from 22°C to 60°C in about 85 s. |
| Hotend with the tuned values | 198°C in 35 s from a cooled hotend (start temperature not logged); overshoot to 204.8°C on the way up, then 199.2 to 200.2°C with the part fan at full |
| Bed with the tuned values | 59.9 to 60.1°C over three and a half minutes |
| Probe repeatability | 10 samples within 0.005 mm cold and 0.006 mm with the bed at 60°C |
| Z lifts of 50 mm at 10, 20 and 40 mm/s | The probe found the bed within 0.01 mm after each. Z keeps position at its full configured speed. |
| X/Y speed ladder, two passes of a full-bed pattern per level | Home position within 0.4 mm (one skipped step) after every level: 100, 150 and 200 mm/s at 2000 mm/s², 200 and 250 at 3000, 250 and 300 at 4000, 300 at 5000 |
| Bed mesh, 5×5, bed at 60°C | 0.38 mm between lowest and highest point, a steady slope: the right-hand side reads about 0.3 mm higher than the left |
| Part fan, heatbreak fan | Both seen spinning by the owner once the plugs were on the right sockets. The heatbreak fan output switches on above 50°C. |
| Unload button | Works. `UNLOAD_FILAMENT` heats the hotend to 185°C first (about 45 s from cold) and only then retracts, so nothing seems to happen at first. |
| Extruder | Retracted 105 mm on unload and took a 30 mm extrude at 200°C without an error. What came out of the nozzle was not looked at. |

**Probe Z offset: 3.308 mm**, from the owner's `PROBE_CALIBRATE` on 2026-12-03 after fitting the 0.3 mm nozzle (nozzle at 150°C, bed centre, saved with `SAVE_CONFIG`). The bed was not heated for it (21°C); the earlier values below were found with the bed at 60°C, so the first layer on a hot bed may want a small correction. Everything tuned on the 0.4 mm nozzle is to be redone: pressure advance (still 0), the flow caps in the slicer's filament presets, and the slicer's printer and process presets, which do not exist for 0.3 mm yet.

History with the 0.4 mm nozzle: the owner's paper test on 2026-11-28 (bed at 60°C, nozzle at 150°C, bed centre) gave 3.249, and the owner then asked for 0.02 mm closer to the bed (3.269). On 2026-11-29, after a day of prints at 3.269, the owner judged the first layer a little high and asked for 5 to 8% closer: 0.013 mm, which is 6.5% of the 0.2 mm first layer. That gave 3.282; the owner asked for the same step again the same evening, giving 3.295. A larger number puts the nozzle closer to the bed. Each step is about twice the probe's repeatability, so one first layer may not show it.

The PID values and the Z offset live only in the `SAVE_CONFIG` block of the host's `printer.cfg`. If the host is rebuilt, type them back in from here. A saved `[bed_mesh default]` profile sits there too; nothing loads it, since every print takes its own mesh.

`SAVE_CONFIG` with the heaters on leaves Klipper in an error state ("Can not update MCU 'mcu' config as it is shutdown"): the board shuts itself down when the host stops talking to it mid-heat. A `RESTART` or `FIRMWARE_RESTART` clears it; nothing is lost.

Not done:

- **A print.**
- **The bed's tilt**, if it is wanted out mechanically: see "The bed's tilt". The mesh handles it as it is.
- Which physical end X and Y home to, by eye.


## Probing and bed mesh

Changed on 2026-11-28 after the owner asked for a faster bed scan and a mesh run stopped with "BLTouch failed to deploy".

- **`sample_retract_dist` 2.5 → 4.** The failure came on the fifth touch at the seventh mesh point, on the high side of the bed: with 2.5 mm of lift the pin did not always have room to drop again. Three full meshes at 4 mm (about 125 deployments) ran without one.
- **`samples` 5 → 2, `lift_speed` 20.** The probe repeats within 0.006 mm, so five touches per point bought nothing.

| Settings | Full 5×5 mesh, bed at 60°C |
|---|---|
| 5 samples, retract 2.5 (old) | about 215 s |
| 2 samples, retract 4, lift 20 mm/s | 92 s |
| 1 sample, retract 4, lift 20 mm/s | 56 s |

The largest difference at any point between a 2-sample and a 1-sample mesh was 0.015 mm; between two 2-sample meshes it was 0.018 mm. One sample is therefore as good as two by this measure; two is kept so a single bad touch is caught by `samples_tolerance`. A print normally meshes only the area it uses (`bedmeshtype` 1), which is quicker still.

The same three meshes put the bed's range at 0.28 to 0.29 mm, against 0.38 mm earlier in the day, still as a slope that is high on the right.


### Z speed and probe speed

Measured later on 2026-11-28, each lift checked by probing the bed afterwards.

| Test | Result |
|---|---|
| 50 mm lifts at 40, 45 and 50 mm/s (400 mm/s²) | Position kept, within 0.005 mm |
| 56 mm lift at 60 mm/s | **Lost 28 mm on the first lift.** Z stalls somewhere between 50 and 60 mm/s. |
| 40 mm/s at 800 and 1500 mm/s², a 50 mm lift and five 4 mm hops each | Position kept, within 0.002 mm |
| Probe touch at 5, 10, 15, 20 mm/s, 10 touches each | Spread 0.005, 0.004, 0.007, 0.010 mm |

Set from that:

- `max_z_velocity` stays at **40 mm/s**. A Z stall leaves Klipper believing the nozzle is higher than it is, which is how a nozzle ends up in the bed, so the cap keeps its distance from the stall.
- `max_z_accel` 400 → **800**.
- Z homing's first approach 20 → **40 mm/s** (the second, measuring touch stays at 5), `z_hop_speed` 15 → **40**, BLTouch `lift_speed` 20 → **40**.
- BLTouch `speed` (the touch) 5 → **15 mm/s**.
- `homing_retract_dist` 2 → **4**, for the same reason as `sample_retract_dist`: room for the pin to drop again.

With these loaded: a full 5×5 mesh at 60°C takes **56 s** (87 s with the touch at 5 mm/s, about 215 s at the start of the day), and no point differs by more than 0.011 mm between the two touch speeds. Five Z homes in a row, each followed by a probe, agreed within 0.005 mm.

If a probe ever reports the bed far from where Klipper expects it, the nozzle is at probe height and Klipper's Z is wrong: correct it with `SET_KINEMATIC_POSITION Z=0` and lift before sending any other move.

### The bed's tilt

From the last mesh of 2026-11-28 (bed at 60°C), with a plane fitted to the 25 points:

- **Across X: 0.19 mm over the 140 mm probed**, reading higher on the right (0.13 mm per 100 mm).
- **Along Y: 0.10 mm over the 155 mm probed**, reading lower at the back.
- **With the tilt taken out the surface is flat within 0.07 mm** (0.02 mm rms).

So the plate itself is flat and sits slightly tilted to the motion. The mesh corrects this amount. Which way the X arm is cantilevered was not looked at; a free end that droops would read high in the same way.


### Bed mounts

The bed sits on three mounts in a triangle, adjusted with M4 screws (0.7 mm per turn). Their positions, read on 2026-11-28 with the owner holding the nozzle over each in turn:

| Mount | Nozzle over the mount | `[screws_tilt_adjust]` position (probe over the mount) |
|---|---|---|
| Left | X51, Y88 | 22, 102 |
| Right front | X126, Y51 | 97, 65 |
| Right back | X126, Y126 | 97, 140 |

- **`SCREWS_TILT_CALCULATE`** (after `G28`) probes over each mount and prints its height and how far to turn the two right-hand screws to match the left one. Its turn counts are clock-face minutes: `00:15` is a quarter turn.
- **Clockwise lowers the bed, counter-clockwise raises it**: the mounts compress as the screw tightens (per the owner). In Klipper's naming that is `CCW-M4`, which is what the config has, so the command's CW/CCW advice can be followed as printed.
- A mount height read straight off the probe can differ from the mesh's fitted plane by several hundredths of a millimetre, because the plate is not perfectly flat. The direct probe is the one to level by.
- `~/screws_check.py` on the host heats the bed to 60°C, takes a mesh, fits a plane and then runs `SCREWS_TILT_CALCULATE`, printing both.

The first run, with the owner part-way through adjusting: left +0.100 mm, right front +0.006 mm, right back -0.145 mm, so the right front needed raising by 0.09 mm (an eighth of a turn counter-clockwise) and the right back by 0.24 mm (a third of a turn counter-clockwise).

After the owner's adjustments the same afternoon (16:07): the three mounts within 0.03 mm of each other, mesh range 0.17 mm, tilt 0.07 mm across X and 0.03 mm along Y. What is left is the plate's own unevenness, about 0.10 mm, which no screw removes. One pass in between read 2.9 mm of tilt; the cause was not established and the next reading was back to normal, so treat a sudden large tilt as a seating problem before turning screws. The owner prefers tightening-only corrections: `SCREWS_TILT_CALCULATE DIRECTION=CW` gives them, using the lowest mount as the reference.

## Accelerometers and input shaper, 2026-12-06

A BTT ADXL345 V2.0 (an RP2040 and an ADXL345 on one small USB-C board) is fitted to the toolhead for good and plugged into the Pi. It is in `toolhead-kevin.cfg` as the MCU `btt_adxl345`. **Klipper does not start while it is unplugged, and stops if its USB link drops, a print included.** The toolhead moves in X and Z and the bed in Y, so this sensor measures X and Z only.

A second board of the same kind is mounted on the bed for Y. There is one USB cable for the two until an extension arrives, so the bed board is not in the config yet; see "The bed board" below.

**The toolhead board.**

- **As delivered it did not show on USB**: nothing at all on most attempts, once a device that failed to identify itself. Plugged in with its BOOT button held it appeared as the chip's boot drive, and with Klipper's firmware on it both cables tried work. So the cause was whatever firmware it came with, not a cable.
- **Firmware:** Klipper `v0.14.0-7`, built on the host for the RP2040 with no bootloader, USB, and the flash chip set to "GENERIC_03H with CLKDIV 4". That is what BTT's manual (revision of 2025-05-07) gives, and it is not Klipper's default. The USB serial number is set to `btt_acc`, the name BTT's sample config uses, so the device path names no chip id. Build settings are in `~/firmware-configs/config.accel` on the host and the output in `~/klipper/out-accel/`.
- **Flashing needs no sudo here:** `make KCONFIG_CONFIG=$HOME/firmware-configs/config.accel OUT=out-accel/ flash FLASH_DEVICE=2e8a:0003 NOSUDO=1` with the board in boot mode.
- **Pins** are from BTT's sample config (github.com/bigtreetech/ADXL345, commit `e2cfab0`).
- **Orientation:** `axes_map: y, -z, -x`. Measured from one X move and one Z lift: a push towards +X shows on the chip's Y, and one towards +Z on the chip's X, negative. The Y entry follows from those two; nothing on the toolhead moves in Y to check it.
- **Noise at rest:** 26 to 38 on each axis (Klipper's guide wants under 100).

**Resonances,** both at the bed centre, 20 mm up, cold:

| Axis | Test | Peaks | Fits (frequency, vibration left, smoothing) |
|---|---|---|---|
| X | Klipper's defaults: 5–135 Hz, `accel_per_hz` 60 | 73.2 and 82.4 Hz, a small one at 119 Hz | `ei` 90.0 Hz, 0.0%, 0.042; `mzv` 74.6 Hz, 1.2%, 0.039; `zv` 85.6 Hz, 11.8%, 0.027 |
| Z | 5–100 Hz, `ACCEL_PER_HZ=7` | 30.5 Hz (largest), 45.8 and 88.5 Hz | `3hump_ei` 55.8 Hz, 3.2%, 0.290; `ei` 35.6 Hz, 5.7%, 0.260; `mzv` 27.2 Hz, 6.6%, 0.275 |
| Y (bed board) | Klipper's defaults | A broad one from 45 to 72 Hz, highest at 57 Hz; taller ones at 110 and 122 Hz | `2hump_ei` 85.4 Hz, 0.5%, 0.078; `3hump_ei` 97.4 Hz, 0.1%, 0.095; `mzv` 68.8 Hz, 7.0%, 0.044; `ei` 41.2 Hz, 8.9%, 0.194 |

- **Saved for X:** `ei` at 90.0 Hz. It covers both X peaks, and its fitted acceleration ceiling (14700 mm/s²) is far above the 5000 limit.
- **Saved for Y:** `2hump_ei` at 85.4 Hz, the fit Klipper recommends. It covers the broad low peak and the pair above 100 Hz; `mzv` leaves 7% behind. Its fitted acceleration ceiling is 7700 mm/s², still above the limit.
- Like the PID values, both are in the `SAVE_CONFIG` block of the host's `printer.cfg`, written there by hand; the files as they were are kept beside it. No print has run with them yet.
- **Z is measured but not shaped.** The Z test's default strength needs `max_z_accel` 1550, and kevin has 800, so it ran at under half strength. Treat its numbers as a first reading.
- Raw sweeps are on the host in `~/resonance-2026-12-06/`. Klipper's `calibrate_shaper.py` needs matplotlib, which is not installed; `~/shaper_fit.py <klipper dir> <raw file>` calls the same fitting code and prints the peaks and fits. `~/dir_check.py` reads the orientation from a recording of one X move and one Z lift.
- After a test Klipper leaves the toolhead up to about 20 mm from the test point: this version sweeps the toolhead slowly from side to side while it shakes.

**The bed board.**

- It came with BTT's own Klipper build (`v0.11.0-259`, 2023) and showed on USB straight away under the name `btt_acc`. This Klipper cannot use firmware that old: the first error is `Unknown spi_bus`.
- It now runs the same build as the toolhead board with the serial number `btt_acc_bed` (`~/firmware-configs/config.accel-bed`, `~/klipper/out-accel-bed/`), so the host can tell the two apart and both can be plugged in at once later. A board already running Klipper needs no BOOT button: `make … flash FLASH_DEVICE=/dev/serial/by-id/<its path> NOSUDO=1` with the Klipper service stopped.
- As mounted, the chip's X points up and its Y lies along the bed's travel. Which way along was not measured.
- **Measuring Y with one cable:** move the cable to the bed board; Klipper stops with "Lost communication". Copy `toolhead-kevin.cfg` into the host's config folder with `btt_acc` changed to `btt_acc_bed` in the serial path, point the include in `printer.cfg` at the copy, and restart. Klipper then treats the bed board as its accelerometer, wrong axis labels included, which does not matter for a shaper fit: it uses the sum over the three axes. Put the include back when the cable returns to the toolhead.
- **Once both are plugged in,** the bed board needs its own `[mcu]` and `[adxl345 bed]` sections, and `[resonance_tester]` needs `accel_chip_x`, `accel_chip_y` and `accel_chip_z` in place of `accel_chip`.


## Slicer profiles

OrcaSlicer presets for this printer ("Kevin", with "@V-Minion" process and filament presets) were converted from the old SuperSlicer V-Minion set on 2026-11-28. The same day a family was added on top of the ladder results; each tier's speed and acceleration is a level the ladder actually ran:

| | Standard | Faster | Fastest | Ultra |
|---|---|---|---|---|
| Layer height | 0.2 | 0.2 | 0.2 | 0.3 |
| Walls / infill / travel, mm/s | 200 (outer wall 100) | 250 (outer wall 200) | 300 | 300 |
| Acceleration, mm/s² | 3000 | 4000 | 5000 | 5000 |
| Top surface and gap fill, mm/s | 60 | 100 | 150 | 150 |
| Bridges, mm/s | 40 | 50 | 60 | 60 |
| First layer, mm/s (1500 mm/s²) | 30 | 40 | 50 | 50 |

All four: 0.4 mm lines, 3 walls, 3 top and 3 bottom layers, 10% gyroid, 0.2 mm first layer.

Slicer estimates, ProtoPasta HTPLA profile (225°C, 17 mm³/s, 15 s minimum layer time):

| Part | Normal (old) | Standard | Faster | Fastest | Ultra |
|---|---|---|---|---|---|
| 30 mm Orca cube | 54m 07s | 47m 46s | 45m 36s | 44m 24s | 30m 55s |
| Thin-walled drawer, 54 × 74 × 39 mm | 2h 00m | 1h 10m | 1h 06m | 1h 03m | 45m 01s |

- **The three 0.2 mm tiers end up close together** because two other things set the pace: the filament's 15 s minimum layer time (the cube has 150 layers, so 37 minutes of it is that floor) and the hotend's melt rate, which caps a 0.2 × 0.4 mm line at about 240 mm/s for this filament and 170 mm/s for the 12 mm³/s silk PLA.
- The printer preset's limits were raised to 300 mm/s and 5000 mm/s² to let these through. The older profiles (Normal, Fast and so on) ask for 2000 to 3000 mm/s² and now get it, where the old 1500 limit used to hold them back.
- None of the four had been printed when this was written.


## Host

Set up on 2026-11-28 on a blank MainsailOS image. The old host and its `printer.cfg` are gone.

| | |
|---|---|
| Computer | Raspberry Pi 4 Model B (the plan had been a Pi Zero 2), wired Ethernet, booting from a USB flash drive |
| System | MainsailOS, Debian 13, 64-bit |
| Klipper | Mainline Klipper `v0.14.0-7-ge6c3e65fd` since 2026-11-29, updated through Moonraker's update manager from the image's `v0.13.0-642-g77d5d942e`. The mainboard and the host MCU still run the `v0.13.0-642` firmware; Klipper starts with them and reports no warnings. The Mercury machines run Kalico; this one does not. |
| Moonraker | `v0.10.0-19-g1ed102e` |
| Plugin | `led_effect` (checkout `266f104`, 2026-03-16) linked into `klippy/extras/`, with a line in Klipper's `.git/info/exclude` so the tree does not show as modified |

What the image needed:

1. **Host MCU**, for the filament sensor pins. Built with a config holding only `CONFIG_MACH_LINUX=y`, copied to `/usr/local/bin/klipper_mcu`, `scripts/klipper-mcu.service` installed and enabled, login user added to the `tty` group. This is the only step that used `sudo`, which asks for the account password on this image.
2. **`led_effect`**, cloned and linked by hand as above.
3. **Both config repositories** in `~/printer_data/config/`.
4. **`printer.cfg`** as described under "Config files".
5. **`moonraker.conf`**: one added line including this printer's file from the Moonraker config repository (power relay on GPIO27, job queue). The original is kept beside it as `moonraker.conf.pre-kevin-2026-11-28`.
6. **Mainboard firmware**, built but not flashed: STM32G0B1, 8 KiB bootloader, 8 MHz crystal, serial on USART2 (PA3/PA2) at 250000 baud. The image is in the config folder as `firmware/firmware.bin`, where Mainsail can download it.

The image already had the serial port ready (`enable_uart=1`, Bluetooth overlay disabled, no serial console), so none of the Pi-side changes listed under "Raspberry Pi link" were needed. The firmware build configs are in `~/firmware-configs/` (`config.rpi`, `config.mainboard`) and the builds in `~/klipper/out-rpi/` and `~/klipper/out-mainboard/`.

State at the end of 2026-11-28:

- **The config loads offline** against the firmware built above (Klipper's batch mode, the method in `thebrain.md`): every pin in the converted config exists on this board's processor and no option is rejected by mainline Klipper. That says nothing about whether the wires are on those pins.
- **The board is an SKR Mini E3 V3.0, and it came with Marlin on it.** Its boot message on the serial link, read at 115200 baud while the relay was switched on: `Marlin bugfix-2.0.x`, author `BigTreeTech, SKR-mini-E3-V3.0`, compiled 2022-10-11.
- **Klipper was flashed from an SD card the same day.** `firmware.bin` was copied to the FAT partition of a card that also held another system's second partition; the bootloader took it as it was. Afterwards the Marlin message was gone and the board sent Klipper's periodic `stats` messages at 250000 baud, which decode with a valid checksum against the dictionary of the build above. `scripts/flash-sdcard.sh` could not be used because no Klipper build was answering.
- **Klipper host update, 2026-11-29: `v0.13.0-642` to `v0.14.0-7`**, 195 commits, done with the printer idle and its relay off. The config needed no changes: the three entries added to Klipper's `Config_Changes.md` in that range are a corrected `PID_CALIBRATE` calculation (stored values stay valid), a removed `TEMPERATURE_PROBE_CALIBRATE` parameter this printer does not use, and an internal change to `probe:z_virtual_endstop`. The update also moved `greenlet` and `cffi` in the Python environment. Neither firmware was rebuilt: the mainboard needs the SD card (or `scripts/flash-sdcard.sh` with a card left in the board) and the host MCU needs `sudo`. The version string ends in `-dirty` because of the `led_effect` plugin's link in `klippy/extras`; it did before the update too. Not yet printed on.
- **Moonraker's own update entry can show as invalid with version `?`.** Seen 2026-11-29: its last check had failed to reach GitHub, and Moonraker then lists the entry with no version at all. A refresh of that one entry fixed it. The entry also carries a standing note about an untracked `timelapse.py`: a link left by the image's timelapse plugin, which is installed but switched off in `moonraker.conf`. It does not block updates.
- **Klipper connected at the end of 2026-11-28** (`v0.13.0-642-g77d5d942e` on the mainboard and the host MCU), after three rounds on the two link wires. What went wrong, in order: no link wires at all; the board's transmit reaching the Pi but nothing arriving at the board (neither Marlin nor Klipper reacted to anything sent, while the Pi's own pin 8 was seen going low during a serial break); then the two wires swapped. Two checks that settled it from the host: with a pull-down on the Pi's receive pin, a missing wire reads low and a live board reads high; and fast-sampling the Pi's pins through `/dev/gpiomem` with pin 8 set as an input showed the board's 4 µs bits arriving on the wrong pin.
- **First readings with nothing heated or moved:**
  - Hotend thermistor 21°C. All four TMC2209 drivers accepted their settings over UART. Probe reads open with the pin stowed. Unload button reads released.
  - **Bed thermistor read about -80°C and drifted** at first, which is an open input. The owner fixed the connection and it then read 21°C, matching the hotend. The config's `min_temp: -130` for the bed hid the fault from Klipper. It is now 0, the same as the hotend's, so an open bed thermistor stops Klipper at start-up.
  - **X and Y endstops read TRIGGERED at rest.** These are the drivers' stall signals on `PC0` and `PC1`. Triggered while idle most likely means the X-DIAG and Y-DIAG jumpers are not fitted, leaving the pins pulled high. Homing must not be tried until both read open at rest: with `homing_retract_dist: 0` a triggered pin would be accepted as "home" wherever the axis happens to be.
  - Filament sensor reads "filament present" (GPIO6 low), and the owner confirmed filament was in it.
- **The power relay works** from Moonraker on GPIO27 and is left off. With `klipper` bound to the relay in Moonraker, the Klipper service stays stopped while the printer is off.
- **The host had no route to the internet during the install.** Every outbound connection timed out, so the repositories and the plugin were copied over from another computer. The owner opened it up later the same day; `git fetch` from GitHub and the package mirrors answer now.
- The camera service fails to start; no camera has been set up.

### Obico, 2026-11-29

The owner installed the Obico plugin for Klipper (`moonraker-obico`, v2.2.8) with its own installer and linked it to their self-hosted Obico server.

What the installer put on the host:

- The plugin in `~/moonraker-obico` with its own Python environment beside it, and a `moonraker-obico` system service.
- `moonraker-obico.cfg` in the config folder. It holds the link token for the server, so it stays on the host and out of this repository.
- `[include moonraker-obico-update.cfg]` at the end of `moonraker.conf` (an update-manager entry for the plugin) and `[include moonraker_obico_macros.cfg]` in `printer.cfg`, the latter a link into the plugin's folder. The macros are for layer-change reporting and re-linking.

What it took to load them:

- Klipper had restarted after the install and already had the macros.
- Moonraker needed a restart to see the update entry and to manage the service. **A Moonraker restart switches the printer off:** the relay's `initial_state` is off, and Klipper stops with it. It was switched back on straight away because the nozzle was still at 90°C and the heatbreak fan stops with the power.
- After that Moonraker lists `moonraker-obico` among its services and its update entry is valid.

State afterwards:

- The plugin reaches the server over HTTP and is linked (the server returns the printer's record).
- **Its live connection to the server did not stay up at first.** The server accepted the connection, sent its first message, and closed it about half a second later with WebSocket code 1011 (an internal error on the server's side). A test connection from the host that sent nothing at all was closed the same way, so the cause was on the server. The owner fixed the server the same morning; since 10:27 the connection has held.
- **Never open a second connection with the printer's link token.** A repeat of that test, made after the server was fixed, was a second connection on the same token. The server closed both with code 4321, and the plugin logs "Shared auth_token detected. Shutting down" and stops reconnecting until its service is restarted. To check the connection, read `moonraker-obico.log` instead.
- With no camera, the plugin logs a failed snapshot every couple of seconds and its video stream does not start. Failure detection needs a camera.

### Filament button, 2026-11-30

The owner wanted the filament sensor's button to switch the printer on, and only the button, not the filament-insert switch. Klipper cannot do that: it is stopped while the relay is off. So the button moved from Klipper's `[gcode_button filament_unload]` to a `[button filament_unload]` section in this printer's Moonraker file, which is read all the time.

- **Printer off:** a press switches the relay on and Klipper starts. The owner pressed it on 2026-11-30: relay on, Klipper ready about five seconds later.
- **Printer on and Klipper ready:** a press runs `UNLOAD_FILAMENT`, as before. Not yet pressed since the move. From off it therefore takes two presses to unload, the second once Klipper is up; a press in between does nothing.
- The filament-insert switch (GPIO6) is still Klipper's and cannot switch anything on.
- **Only one program can hold a pin.** Klipper's config must not name GPIO5 again while Moonraker has it, or Moonraker's button fails to load. The host MCU service keeps a pin claimed after Klipper stops, so when moving a pin from Klipper to Moonraker, restart Klipper with the new config (`FIRMWARE_RESTART`) before restarting Moonraker. `gpioinfo` on the host shows who holds each line.
- **Restarting Moonraker switches the printer off** (`initial_state: off` on the relay). Do it between prints, with the hotend cool.
- Moonraker's log does not record what asked for a power-on, so a press cannot be told from a click in Mainsail afterwards.

### Holding the button: filament sensor off, and cooldown, 2026-12-03

Written and loaded on 2026-12-03 at the owner's request. Both macros were run from the console with the printer idle and cold, reading the strip's colour data and the sensor state back: the sensor went off and on, the blue end LEDs came back within 3 s of every effect being stopped, and `COOLDOWN` switched the printer off 30 s later. The button itself has not been pressed since, and nobody has yet looked at the colours on the strip.

- **With the printer on, how long the button is held decides what it does:** under 1 s unloads, 2 to 5 s switches the filament sensor off or back on (`TOGGLE_FILAMENT_SENSOR`), and 5 s or more starts the cooldown (`COOLDOWN`). Both macros can also be typed in the console. A hold between 1 and 2 s does nothing, so letting go early does not start an unload. Moonraker measures the hold when the button is released, so nothing happens while it is still held. With the printer off, any press or hold only switches it on.
- **Cooldown is the idle timeout's shutdown, started by hand:** motors and heaters off, part fan on full, and the printer switches itself off once the hotend and bed are both below 50°C. The strip flashes white once. It is refused during a print or a pause. Heating something again cancels the power-off, as it does after the idle timeout.
- **Sensor off means both halves:** no pause on runout and no `LOAD_FILAMENT` when filament is pushed in. Klipper switches the sensor on again at every start, so "off" lasts until the next restart or power-off.
- **The LED strip shows the state.** Going off: three blue blinks, then the two end LEDs (1 and 14) stay blue for as long as the sensor is off. Going on: one green flash and the blue goes out. The sensor's own light cannot be used: it follows the sensor's switches and has no input from the printer (designer's page, read 2026-12-03; the schematic was not read).
- The LED plugin adds effects that run together (read in its source at the installed checkout), so the blue sits on top of the state colour: on a yellow strip the end LEDs look pale blue, not pure blue. The shared macros stop every effect at each state change, so a timer puts the blue back every 3 s while the sensor is off; it can be missing for up to 3 s after a state change.
- **After a start the strip is a plain yellow with no effect running** (`startupinit` is False), and an effect that stops leaves its LEDs dark. Found on the printer on 2026-12-03: the first version left the strip dark after a flash. When a flash ends with no state effect running, the strip's configured colour is now put back with `SET_LED`. That is done once per flash, not on the 3 s repeat, because `SET_LED` counts as activity for the idle timeout.
- While `UNLOAD_FILAMENT` is running, Moonraker is waiting on it and handles further presses only afterwards.

## Behaviour inherited from shared files

- `startupinit` is False since 2026-11-28, as on thebrain: a Klipper start does not heat, home or sweep the bed. `warmonboot: 1` only takes effect if it is turned back on.
- `_CLIENT_VARIABLE` (added 2026-11-28) points Mainsail's `PAUSE`, `RESUME` and `CANCEL_PRINT` at the shared `_PAUSE_HOOK`, `_RESUME_HOOK` and `_CANCEL_HOOK`: LED state changes, a 1 mm retract on pause and 5 mm on cancel, park with a 5 mm lift, and the power-off countdown after a cancel. Pause, resume and cancel are not yet exercised on this printer.
- **The park lift is 5 mm here, not thebrain's 15.** `PRINT_END` first lifts Z to 95% of its travel (171 of 180 mm) and then parks. With a 15 mm lift the park height was clamped to exactly 180, and the move across to the park corner was rejected (`Move out of range: 175 180 180`) because the bed mesh adds a few microns there. That ended the first print after the change in an error on 2026-11-28, with the part fan left on. A print that itself ends above about 175 mm would still hit this; the mesh has no fade configured.
- **Prime line on** since 2026-11-28 (`wipeline` 1, set in `_Printer_Variables` only and copied into the saved variables at boot, as on the Mercury machines). `PRINT_START` draws it 5 mm to the left of the print's first-layer bounds, which the slicer passes as `SIZE` (measured on a sliced file: the bounds include the skirt). The first version, one thin 60 mm line carrying 4.5 mm of filament, was judged far less effective than the Bambu A1 mini's purge line by the owner on 2026-11-29. Since then `WIPE_LINE` follows the A1 mini's start G-code: 20 mm of fat line carrying 10 mm of filament at 6 mm³/s, 25 mm of thin line, and a fast 5 mm move at half height to break the strand. 50 mm in all. Rendered for several print positions, not yet printed.
- **Print start follows the A1 mini where this printer can** (2026-11-29, the owner's direction: copy Bambu behaviour when it is sensible and supportable). Read from the A1 mini's start G-code: it homes and levels with the nozzle at 140–170°C, pulls back only 1 mm, and reaches print temperature parked over its purge chute just before the purge line. kevin used to probe 10°C short of print temperature with 10 mm pulled back. With `probe_temp: 150` in `_Printer_Variables`, `PRINT_START` now homes and meshes at 150°C (a nozzle still hot from the last print gets 1 mm pulled back and is left to cool to 170°C first), then `WIPE_LINE` heats to print temperature 5 mm above the start of the line, pushes 1.2 mm back and draws the line. Not copied: the flush of about 100 mm of filament and the wipe on a pad (no chute or wiper here), the flow calibration lines and the vibration check (Bambu firmware features), and the wipe down to the bed surface (stops at 0.15 mm). Cost: the heat-up from 150°C now comes at the end of the start sequence. On the first run (2026-11-29, from a warm nozzle, bed from 21°C to 65°C, 225°C print temperature) the start took about 3.5 minutes to reach the line, of which the last heat-up was roughly 40 s. That first run stopped at the line: Klipper refused the fat stretch ("Move exceeds maximum extrusion (1.203mm^2 vs 0.640mm^2)") and the print was cancelled before any line was drawn. The template rendering done beforehand cannot catch a limit Klipper applies to the finished move. Fixed with `max_extrude_cross_section: 2.0` on kevin's extruder; `WIPE_LINE` now also reads that limit and pushes less filament where it is lower. The line itself has still not been printed. **The wait at the line was mostly the nozzle settling, not heating** (measured on a print on 2026-11-30, 150°C to 220°C): 25 s to reach 220°C, then 40 s more while it overshot to 225°C and drifted back, because `M109` only returns once the temperature is within 1°C of the target and steady. The owner asked why the nozzle sat over the bed for so long. `WIPE_LINE` now sets the target and goes as soon as the nozzle is within 2°C below it, so the line may be drawn a few degrees hot.
- No `[firmware_retraction]` section since 2026-11-28: the slicer presets retract themselves (0.5 mm), and Mainsail's pause and cancel use their own retract. `G10`/`G11` are therefore not available.
- **A filament runout pauses the print only if the sensor still reads empty 2 s later** (since 2026-11-28). The switch gives false "no filament" readings when the toolhead is thrown around: four during the X/Y speed ladder, one during a mesh and one that paused a real print, against a line that was dead steady for 20 s at rest and through a 26-minute print capped at 1500 mm/s². Measured on the Pi's pin during a 24-minute print at 4000 mm/s² (Faster profile): four false readings, lasting 0.002, 0.007, 0.008 and 0.26 s. Klipper saw three runout events from them, the confirmation ignored all three, and the print finished. So 2 s leaves a wide margin over the longest one seen. Each ignored reading prints a line in the console. A real runout is seen 2 s later than before, which at this hotend's top flow is about 14 mm of filament.
- The shared idle timeout's paused branch sets Mainsail's `idle_state` variable on `RESUME`. That needs a reasonably current `mainsail.cfg` on the host. Unverified here.
- `Z position_min` is -1 (was -5 until 2026-11-28). With the probe offset calibrated, Z0 is the bed surface, so this number is how far a probing or printing move could push the nozzle into the bed if something goes wrong; the mounts compress by more than that. It has to stay below zero because the mesh and small offset tweaks take the first layer slightly negative in places. It does not limit Z homing itself, which runs until the probe triggers; Klipper's BLTouch check before each deployment is what guards that.

## To check when someone is at the machine

- That nothing depended on the old bed `min_temp` of -130: with 0, a room below freezing stops Klipper, as the hotend's limit of 0 already did.
- The supply voltage (the fans run on it and work, so they match).
- That the shared macros behave on mainline Klipper: they were last exercised on Kalico.
- That pause, resume and cancel behave after the 2026-11-22 macro change.
- That the filament button still unloads with the printer on, now that Moonraker reads it (2026-11-30).
- A print with the X and Y input shapers saved on 2026-12-06, and whether the accelerometer's USB link stays up through one (`bytes_retransmit` and `bytes_invalid` for `btt_adxl345` in `klippy.log`).
- The filament button's holds, by hand: 2 to 5 s switches the sensor off and on, 5 s or more starts the cooldown, and a short press still unloads. Also whether the blue end LEDs can be told apart from the strip's state colours (2026-12-03).
