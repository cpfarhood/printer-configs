# kevin

RatRig V-Minion, cartesian. Named `hellonurse` until 2026-11-28; the files were `printer-hellonurse.cfg`, `toolhead-hellonurse.cfg` and `docs/hellonurse.md`, and older commits and pull requests use that name.

**The wiring and pin tables here are read from the config files, their history and BigTreeTech's documents, not from the machine.** On 2026-11-28 the owner wired it to a new host (see "Host" below). The host is set up, the board runs Klipper and connects with the converted config. Nothing has been heated or moved yet; the first readings and what they turned up are under "Host".

## Hardware, per config

| Part | What the config says |
|---|---|
| Mainboard | BTT SKR Mini E3 V3.0: the owner said so on 2026-11-28 and the board's own boot message confirmed it the same day. The config has swapped boards before: it used this board's pins until 2024-02-04, was converted that day to a BTT SKR Pico (RP2040 `gpioNN` pins) and tuned on it for ten days, and was converted back on 2026-11-28 without a machine to test on. |
| Host link | Pi UART (`/dev/ttyAMA0`, 250000 baud) through the board's TFT header |
| Toolhead | EVA3 "Squirrelbrain" mod, Sherpa Mini extruder, CHC V6 hotend, 0.4 mm nozzle |
| Probe | BLTouch, also used as the Z endstop |
| X/Y homing | Sensorless (TMC2209 virtual endstops), 40 mm/s |
| Motors | X, Y and Z: OMC 17HM15-0904S (0.9°) per the config comments. Z is belted: 16-tooth pulley driving an 80-tooth one, 8 mm of travel per motor turn. |
| Drivers | TMC2209, 0.6 A on X/Y/Z, 0.85 A on the extruder |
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
| Filament sensor, unload-button wire | Raspberry Pi header, GPIO5 (pin 29) | `rpi:gpio5` |
| Filament sensor, power and ground | Raspberry Pi header, 3.3V (pin 1 or 17) and GND (pin 30 or 34) | |
| Power relay, signal wire | Raspberry Pi header, GPIO27 (pin 13) | Moonraker `[power printer]`, in the Moonraker config repository |

- **X and Y home without switches.** The config reads the drivers' stall signal on `PC0` and `PC1`, the X-STOP and Y-STOP pins. That needs the jumpers fitted on X-DIAG and Y-DIAG and nothing plugged into X-STOP or Y-STOP.
- **The BLTouch uses the board's Z-PROBE connector for all five wires.** In the order BigTreeTech's diagram lists the pins, from the end nearest the Neopixel connector: `PC14` white (trigger), GND black, `PA1` yellow (control; orange on some probes), PWR red (5 V), GND brown. For a few hours on 2026-11-28 the trigger pair sat on E0-STOP (`PC15`) because its lead ended in a 3-pin plug; with the wires split that way the probe did not answer its control commands, and the owner re-pinned everything into the one connector. Until 2024-02-04 the config read the trigger on Z-STOP (`PC2`).
- **Check the Z-PROBE pin order against the board before powering up**: red on PWR, brown and black on the two GND pins. A BLTouch with power lights up and cycles its pin twice when the board is switched on, whatever the signal wires are doing.
- **5 V for the BLTouch, TFT header and LED strip** comes through a jumper that selects the on-board 5 V supply or an external module. It has to be fitted for the probe and LEDs to have power.
- **Fans run at the supply voltage.** Which supply this machine has is not recorded.
- **The filament sensor is an Orbiter filament sensor with four wires:** ground, 3.3 V, filament sense and unload button (its config file in this repository's history is the Orbiter sensor's, v2.2.04). The config reads both signals on the Pi's own pins through the host MCU service (`[mcu rpi]` in `printer-common.cfg`), so the sensor must be powered from the Pi's 3.3 V pin, not 5 V: the Pi's inputs are not 5 V tolerant. Before February 2024 the signals were on the board's I/O header (`PD4`, `PD5`), which has no power pins. The owner's harness is red, blue, green and yellow. The designer's page (orbiterprojects.com, read 2026-11-28) gives blue as ground, red as 3.3 V, green as filament sense and yellow as unload, so green goes to GPIO6 and yellow to GPIO5. That page also says 3.3 V is the recommended supply and advises against inputs pulled up to 5 V. Not yet checked against the sensor board itself.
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
| Speed / accel | 200 mm/s, 2000 mm/s² |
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

After the includes it carries a bring-up block, to be removed piece by piece:

- `[gcode_macro _Printer_Variables]` with `variable_startupinit: False`, so a Klipper start does not heat, home or sweep the bed.
- **Placeholder PID values** for the hotend and bed (the generic numbers from Klipper's example configs) and **`[bltouch] z_offset: 0`**. Klipper will not start without these, and the values the old host had saved are gone: they were never in this repository. A `z_offset` of 0 leaves the nozzle above the bed by the probe's trigger height, which is the safe side. Replace them with `PID_CALIBRATE` and `PROBE_CALIBRATE`, each followed by `SAVE_CONFIG`, before printing.

## Host

Set up on 2026-11-28 on a blank MainsailOS image. The old host and its `printer.cfg` are gone.

| | |
|---|---|
| Computer | Raspberry Pi 4 Model B (the plan had been a Pi Zero 2), wired Ethernet, booting from a USB flash drive |
| System | MainsailOS, Debian 13, 64-bit |
| Klipper | Mainline Klipper `v0.13.0-642-g77d5d942e`, as shipped on the image. The Mercury machines run Kalico; this one does not. |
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
- **Klipper connected at the end of 2026-11-28** (`v0.13.0-642-g77d5d942e` on the mainboard and the host MCU), after three rounds on the two link wires. What went wrong, in order: no link wires at all; the board's transmit reaching the Pi but nothing arriving at the board (neither Marlin nor Klipper reacted to anything sent, while the Pi's own pin 8 was seen going low during a serial break); then the two wires swapped. Two checks that settled it from the host: with a pull-down on the Pi's receive pin, a missing wire reads low and a live board reads high; and fast-sampling the Pi's pins through `/dev/gpiomem` with pin 8 set as an input showed the board's 4 µs bits arriving on the wrong pin.
- **First readings with nothing heated or moved:**
  - Hotend thermistor 21°C. All four TMC2209 drivers accepted their settings over UART. Probe reads open with the pin stowed. Unload button reads released.
  - **Bed thermistor read about -80°C and drifted** at first, which is an open input. The owner fixed the connection and it then read 21°C, matching the hotend. The config's `min_temp: -130` for the bed hid the fault from Klipper. It is now 0, the same as the hotend's, so an open bed thermistor stops Klipper at start-up.
  - **X and Y endstops read TRIGGERED at rest.** These are the drivers' stall signals on `PC0` and `PC1`. Triggered while idle most likely means the X-DIAG and Y-DIAG jumpers are not fitted, leaving the pins pulled high. Homing must not be tried until both read open at rest: with `homing_retract_dist: 0` a triggered pin would be accepted as "home" wherever the axis happens to be.
  - Filament sensor reads "filament present" (GPIO6 low), and the owner confirmed filament was in it.
- **The power relay works** from Moonraker on GPIO27 and is left off. With `klipper` bound to the relay in Moonraker, the Klipper service stays stopped while the printer is off.
- **The host had no route to the internet during the install.** Every outbound connection timed out, so the repositories and the plugin were copied over from another computer. The owner opened it up later the same day; `git fetch` from GitHub and the package mirrors answer now.
- The camera service fails to start; no camera has been set up.

## Behaviour inherited from shared files

- `startupinit: True` and `warmonboot: 1`: every Klipper start heats to 185/50°C, homes, and sweeps the bed.
- It has no `_CLIENT_VARIABLE` section. Since 2026-11-22 the shared macros no longer override `PAUSE`, `RESUME` and `CANCEL_PRINT`, so this printer gets Mainsail's defaults with no LED changes on pause or cancel.
- The shared idle timeout's paused branch sets Mainsail's `idle_state` variable on `RESUME`. That needs a reasonably current `mainsail.cfg` on the host. Unverified here.
- `Z position_min` is -5 with the probe as Z endstop. Worth reviewing in the light of the thebrain incident.

## To check when someone is at the machine

- That nothing depended on the old bed `min_temp` of -130: with 0, a room below freezing stops Klipper, as the hotend's limit of 0 already did.
- First power-on with the new host: the startup heat, home and sweep are switched off in the host's `printer.cfg` (see "Config files"). Check that the mainboard answers, then the thermistor readings, before anything is heated or moved.
- `PID_CALIBRATE` for hotend and bed and `PROBE_CALIBRATE`, replacing the placeholders in the host's `printer.cfg`.
- Motor directions, the probe (`QUERY_PROBE` with the pin up and down) and the sensorless homing thresholds, which were last tuned on the other board.
- Supply voltage, that the fans match it, and the 5 V jumper.
- That the shared macros behave on mainline Klipper: they were last exercised on Kalico.
- That pause, resume and cancel behave after the 2026-11-22 macro change.
