# kevin

RatRig V-Minion, cartesian. Named `hellonurse` until 2026-11-28; the files were `printer-hellonurse.cfg`, `toolhead-hellonurse.cfg` and `docs/hellonurse.md`, and older commits and pull requests use that name.

**Everything here is read from the config files and their history. The machine has not been inspected live.** As of 2026-11-28 it has its three axis motors and, by the owner's account, a BTT SKR Mini E3 V3.0, but no host computer and no wiring; the owner plans to bring it back on a Raspberry Pi Zero 2.

## Hardware, per config

| Part | What the config says |
|---|---|
| Mainboard | BTT SKR Mini E3 V3.0, per the owner on 2026-11-28. The config has swapped boards before: it used this board's pins until 2024-02-04, was converted that day to a BTT SKR Pico (RP2040 `gpioNN` pins) and tuned on it for ten days, and was converted back on 2026-11-28 without a machine to test on. |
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
| BLTouch trigger pair (signal, ground) | E0-STOP (PC15, GND, +5V), 5V pin left empty | `PC15` |
| BLTouch control lead (control, 5 V, ground) | Z-PROBE, on its PA1, PWR and GND pins | `PA1` |
| LED strip, 14 LEDs | Neopixel1 (GND, PA8, PWR) | `PA8` |
| Filament sensor, filament-sense wire | Raspberry Pi header, GPIO6 (pin 31) | `rpi:gpio6` |
| Filament sensor, unload-button wire | Raspberry Pi header, GPIO5 (pin 29) | `rpi:gpio5` |
| Filament sensor, power and ground | Raspberry Pi header, 3.3V (pin 1 or 17) and GND (pin 30 or 34) | |
| Power relay, signal wire | Raspberry Pi header, GPIO27 (pin 13) | Moonraker `[power printer]`, in the Moonraker config repository |

- **X and Y home without switches.** The config reads the drivers' stall signal on `PC0` and `PC1`, the X-STOP and Y-STOP pins. That needs the jumpers fitted on X-DIAG and Y-DIAG and nothing plugged into X-STOP or Y-STOP.
- **The BLTouch trigger is on E0-STOP because the existing lead ends in a 3-pin plug.** On this board X-, Y- and Z-STOP are 2-pin and E0-STOP is the only 3-pin endstop socket. Until 2024-02-04 the config read the trigger on Z-STOP (`PC2`). The board's own probe input (`PC14`, on Z-PROBE) is not used.
- **Pin order matters on the two BLTouch plugs.** Z-PROBE reads PC14, GND, PA1, PWR, GND. E0-STOP reads PC15, GND, +5V. Match red to PWR or 5V and brown or black to GND by the printed labels before powering up; which wires the existing plug carries has not been checked.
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
- Shared macro files. The host's `printer.cfg` has not been read, so the exact include list is unverified.

## Behaviour inherited from shared files

- `startupinit: True` and `warmonboot: 1`: every Klipper start heats to 185/50°C, homes, and sweeps the bed.
- It has no `_CLIENT_VARIABLE` section. Since 2026-11-22 the shared macros no longer override `PAUSE`, `RESUME` and `CANCEL_PRINT`, so this printer gets Mainsail's defaults with no LED changes on pause or cancel.
- The shared idle timeout's paused branch sets Mainsail's `idle_state` variable on `RESUME`. That needs a reasonably current `mainsail.cfg` on the host. Unverified here.
- `Z position_min` is -5 with the probe as Z endstop. Worth reviewing in the light of the thebrain incident.

## To check when someone is at the machine

- Read the board's name off its silkscreen: the 2026-11-28 pin conversion rests on the owner's account that it is an SKR Mini E3 V3.0.
- Before the first power-on with a new host: `startupinit` and `warmonboot` make every Klipper start heat, home and sweep the bed. Turn them off for bring-up.
- Motor directions, the probe (`QUERY_PROBE` with the pin up and down) and the sensorless homing thresholds, which were last tuned on the other board.
- Supply voltage, that the fans match it, and the 5 V jumper.
- Klipper fork and version, and the `mainsail.cfg` version.
- That pause, resume and cancel behave after the 2026-11-22 macro change.
