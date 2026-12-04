# pinky

ZeroG Mercury One conversion of an Ender 5 Plus. Sibling of [thebrain](thebrain.md) and built from the same shared files.

**Status, 2026-11-24:** on Kalico with a new probe. Homing, probing, Z calibration and a no-extrusion print all pass. It has not printed with filament since March 2025. The owner shelved it on 2026-11-24 with two things unresolved: its Y axis ignores moves under about ±0.07 mm, and its main board runs at 85–88°C. See "Open items".

**Direction, 2026-11-29:** the owner is refocusing this machine and thebrain into a teardown and a rebuild as one Voron 2.4 with a 250 mm bed, which replaces the plan to return pinky to service on the Octopus. See [voron-2.4-250-plan.md](voron-2.4-250-plan.md). Not dismantled yet as far as these notes know.

## Host and software

| Part | What is there |
|---|---|
| Host | Raspberry Pi 4 Model B rev 1.4, 4 GB, Raspbian 11 with a 64-bit kernel and 32-bit userland, Python 3.9.2, booting from a USB drive. Wired and wireless interfaces are both up. |
| Klipper | Kalico `v2026.11.00` since 2026-11-23, checked out at the release tag. Before that, Danger Klipper `v0.12.0-526-g3fcbc0b4` (December 2024), the same commit thebrain ran before its own move. |
| Boards | Main board BTT SKR Mini E3 V3 (STM32G0B1) on the Pi's serial port at 500000 baud. Toolhead board Mellow Fly SHT42 (STM32F072) on CAN at 1 Mbit, with a Katapult (CanBoot) bootloader. Both confirmed by the saved firmware build configs and by flashing. All three MCUs run `v2026.11.00`. |
| Moonraker | `v0.9.3-62` |
| Plugins | `led_effect` (October 2024 checkout) linked into `klippy/plugins`. `z_calibration` and `dockable_probe` are part of Kalico. |
| Mainsail macros | `mainsail.cfg` dated 2024-01-17. It has the `user_pause_macro` / `user_cancel_macro` hooks and the `idle_state` variable the shared macros rely on. |
| Other services | KlipperScreen, crowsnest, sonar, Obico, Mobileraker companion |
| Power | Same arrangement as thebrain: Moonraker switches the printer through a GPIO relay, off at boot, with `klipper` as a bound service. |

Moonraker took about four and a half minutes after boot to start answering. Until then Mainsail loads but shows a gateway error.

The config checkout on the host has been at `master` since 2026-11-23. Neither `moonraker.conf` nor its shared include has an `update_manager` entry for this repo, so it only updates by a manual `git pull`.

## Config

`printer.cfg` on the host includes, in order:

- `printer-common.cfg`, `printer-mercury_one_plus.cfg`, `toolhead-afterburner.cfg`, `printer-pinky.cfg`, `steppers-ldo_42sth48-2504ac.cfg`
- `mainsail.cfg`
- `macros-common.cfg`, `macro-test_speed.cfg`, `macro-heat_soak.cfg`, `macro-wipe_line.cfg`, `macros-lazy_homing.cfg`, `macros-printer_power.cfg`

The stepper file is the main hardware difference from thebrain:

| | pinky | thebrain |
|---|---|---|
| X/Y/Z motors | 1.8° (200 steps per turn), 2.5 A rated. The file's comments name Fabreek Honey Badger 42HS48-25044A on X/Y and LDO 42STH48-2504AC on Z. | 0.9° (400 steps per turn), 2.0 A rated |
| Microsteps | 64 | 32 |
| Resolution | 320 microsteps per mm | 320 microsteps per mm |
| Run current | 1.35 A on all four, about half the motors' rating (the TMC2209 limit) | 1.35 A on X/Y, 1.25 A on Z |

- The owner confirmed the 200-step motors on 2026-11-23. Because the motors differ, thebrain's resonance figures are not a baseline for pinky; measure pinky on its own.
- The file has a second `[tmc2209 stepper_y]` header that sets `driver_SGTHRS: 110`. Y homes on a physical switch, so it does nothing.
- The extruder is the same on both: 0.9°, 32 microsteps.

### Values that live only on the host

| Setting | Value |
|---|---|
| `[extruder]` PID | kp 18.115, ki 0.693, kd 118.312 |
| `[heater_bed]` PID | kp 50.732, ki 0.505, kd 1274.653 |
| `[input_shaper]` | X mzv 61.0 Hz, Y ei 42.4 Hz (X mzv 63.2 Hz and Y mzv 104.4 Hz until 2026-11-24) |
| `[stepper_z] position_endstop` | 4.796 |
| `[dockable_probe] z_offset` | 7.260 |
| Saved `default` bed mesh | 7×7 over 20…330, range about 0.30 mm, centre high |

Both shaper values were re-measured on 2026-11-24; see "Resonance and Y motion". The old Y value was not a real resonance. They were written into the saved block of `printer.cfg` by hand, and the earlier files are kept beside it as `printer-20261124_*.cfg`. No print has run with them.

### Differences from thebrain in the machine file

| Setting | pinky | thebrain |
|---|---|---|
| `dockable_probe` dock / approach X | 209 | 210.5 |
| `z_calibration switch_offset` | 0.470 | 0.525 |
| `multi_mcu_trsync_timeout` | 0.05 | default (0.025) |
| `lowerbedoncancel` | absent | present |
| LED colours | purple | red |

## History

- 567 jobs, about 961 print hours and 7.2 km of filament.
- Last completed print: 2025-02-27 (PETG at 225°C, 106 minutes).
- The last three attempts, on 2025-02-28 (twice) and 2025-03-07, were cancelled before printing anything.
- The final session's log ends with `Probe triggered prior to movement` twice during the probing at the start of a print, right after a normal reading at 35,165. On a Klicky-style probe that usually means the probe was not on the toolhead or its circuit was open. The printer has not run since, so **assume the probe or its dock needs attention**.
- The same logs show the neopixel update errors and the dead `COMPUTE_MESH_PARAMETERS` and `DOCK_PROBE` calls seen on thebrain. The two calls were removed from the repo on 2026-11-25; this host has not pulled that yet.

## First power-on, 2026-11-23

Done with the repo pulled to `master` and the `startupinit: False` change checked out, bed confirmed clear by the owner.

| Check | Result |
|---|---|
| Klipper start | Ready 7 s after the relay switched on. Nothing heated or moved. Only warning: `off_below` is deprecated. |
| Firmware | Main board and toolhead board both on `v0.12.0-526-g3fcbc0b4` |
| Temperatures | Nozzle and bed both read 19–20°C, matching the frame sensor |
| Endstops | X, Y and Z open at rest. X and Y use physical switches. |
| Homing | `G28` completed normally and parked at 388,85 Z20 |
| Probe pick-up | `ATTACH_PROBE` reported the probe attached |
| Probing at bed centre | Two readings, 7.511 and 7.309 mm, then `Probe triggered prior to movement` |

After the error the probe pin read triggered (open circuit) continuously with the bed 40 mm away, and Klipper reported the probe as docked although the camera shows the dock empty. The 2025-03-07 log has the same pattern: one normal reading, then the same error twice.

What that points to, not yet confirmed by looking at the part:

- The two readings are 0.2 mm apart, against 0.002–0.006 mm on thebrain's probe. The probe moved on its mount between touches.
- The circuit then stayed open. On this probe the magnets are also the electrical contacts, so either the probe unseated enough to lose contact, or the switch stuck pressed.
- Things to look at: magnets loose or dirty, on the probe and on the toolhead mount; the switch plunger sticking; a broken wire at the toolhead.

### Probe replaced, same day

The owner swapped the probe. Two attempts in the console history around the swap failed (one `Probe triggered prior to movement` after a single reading, one `Probe attach failed!`); whether those were before or after the new probe went in is not recorded. Everything after that passed:

| Check | Result |
|---|---|
| `Z_TILT_ADJUST` (run by the owner) | Converged in four passes: range 0.874 → 0.135 → 0.021 → 0.009 mm. The bed had drifted 0.87 mm out of level across the two Z motors while idle. |
| Pick-up and docking | 4 of 4 clean, by the reported probe state |
| Repeatability at bed centre, 3 × 10 samples | Range 0.018–0.019 mm, standard deviation 0.005–0.007 mm. Medians 7.234, 7.230, 7.219. |
| `CALIBRATE_Z`, cold | probe 7.256, switch 12.481, nozzle 5.358 → offset -0.336 mm |

- The repeatability is good enough for the configured 0.033 mm sample tolerance, but about three times looser than thebrain's probe at its bed centre.
- In February 2025, hot and with the old probe, `CALIBRATE_Z` gave offsets of -0.20 to -0.29 mm (probe 7.33–7.41, switch 12.51–12.55, nozzle 5.36–5.42). The new figure is about 0.1 mm lower. Some of that is a cold bed and nozzle; some may be the new switch. `switch_offset` (0.470) was tuned for the old probe, so **check the first layer before trusting it**.
- For a watchdog during `CALIBRATE_Z`, the touches happen at about Z 5.4 over the nozzle pin, Z 12.5 at the switch position and Z 7.3 on the bed.

The camera snapshot address on this host is `/webcam/snapshot`.

### Air print, same day

The no-extrusion test file from thebrain (`audit_airprint.gcode`, 190/50°C, a square at Z20 around the bed centre), run with the repo at `master`.

| Step | Result |
|---|---|
| First attempt | Cancelled itself within a second: `Error during homing x: Communication timeout during homing`. The cancel then powered the cold printer off 30 s later, as designed. |
| Second attempt, `PRINT_START` | Completed in about 7 minutes from cold |
| Tilt adjust inside it | Four passes: 0.820 → 0.122 → 0.020 → 0.003 mm |
| `CALIBRATE_Z`, hot | probe 7.316, switch 12.459, nozzle 5.316 → offset -0.297 mm |
| Adaptive mesh | 3×3 around the object, completed |
| Pause | Parked at X390 Y385, 15 mm up |
| Resume | Went back and carried on |
| Cancel | Both heater targets to 0 at once, parked at X390 Y385 |
| Power-off after cancel | Relay cut 395 s later, when the nozzle fell below 50°C |

- No errors came from the pause, resume or cancel hooks. The LED effects themselves could not be checked; the strip is out of the camera's view.
- The bed was 0.82 mm out of level again at the start, after being levelled to 0.009 mm half an hour earlier. It loses its level every time the Z motors are released. The tilt adjust at each print start corrects it.
- About 2.5 of the 7 minutes were spent after the mesh, waiting for the nozzle to settle: it rose to 191.2°C when the part fan switched off and `M109` waits for it to steady.
- `PRINT_START` ends with an 11 mm extrude after a 10 mm retract, so the "no-extrusion" test does push about 1 mm of filament if any is loaded.
- Not run on pinky: a pause held past the idle timeout, the 4-hour give-up, and an unused printer powering itself off.

### Homing timeout: what the logs show

`Communication timeout during homing` has stopped four print starts in the logs kept on the host: one on 2025-02-27 and two on 2025-02-28 while probing, and one on 2026-11-23 while homing X. X's endstop and the probe are on the toolhead board and the motors are on the main board, so during those moves the host has to pass a keep-alive between the two boards within `multi_mcu_trsync_timeout`, 0.025 s by default. Y and Z home on switches wired to the main board and do not depend on it.

Per-session link counters from the Klipper logs:

| Link | Resent bytes | Invalid bytes |
|---|---|---|
| Toolhead board (CAN) | 0 in every session | 0 in every session |
| Main board (serial from the Pi), 2026-11-23, 22 minutes of homing and probing with heaters off | 9, all at connect | 0 |
| Main board, 2026-11-23, 9 minutes with heaters on | 941 | 279 |
| Main board, 2025-02-27, 4-hour print | 118,057 | 2,263 |

- **The CAN side is clean.** The interface counters on the Pi also show no bus errors.
- **The main board's serial link is not.** Every logged session with the heaters on shows corrupted data, and the one session without them shows none, so it looks like electrical noise from heater switching reaching the wiring between the Pi and the board. Klipper resends, so prints survive it, but a resend waits 0.025 s, the same as the homing timeout.
- **The link errors do not explain every timeout.** In three of the four, including the one on 2026-11-23, neither counter moved in the second the timeout happened. Something else also delays the keep-alive.
- **The LED updates are a candidate.** `Neopixel update did not succeed` is logged in bursts of up to seven a second, and each line means eight failed attempts in a row on the main board. With an animated effect running the main board reports being busy about 11% of the time, against 0.5% with a static one. Not tested: whether the timeouts go away with the effects off.

Change made: `multi_mcu_trsync_timeout: 0.05` in `printer-pinky.cfg`. That is long enough to ride out one resend or one late message. The cost is that if a board really does stop answering during a homing or probing move, the motors run for up to 0.05 s instead of 0.025 s before stopping: 0.25 mm at the 5 mm/s probing speed, 6 mm at the 120 mm/s X homing speed.

## Resonance and Y motion, 2026-11-23 and 24

Measured on Kalico with the toolhead accelerometer. The method, and what the Y results mean for both Mercury machines, are in [mercury-one-motion.md](mercury-one-motion.md). pinky was not printing at the time, so none of this has been checked against a part.

**Y ignores small moves.** At the configured test strength Y stops following once the commanded move falls below about ±0.07 mm, because the motors wind up against friction in Y before the gantry shifts. X follows every move tested. Share of each commanded Y move that reached the toolhead at bed centre (1.0 = follows):

| Size of the move | As found, 2026-11-23 | Belts loosened "a lot" | Belts tightened again |
|---|---|---|---|
| ±0.079 mm | 0.65 | 1.01 | 0.63 |
| ±0.070 mm | 0.64 | 1.14 | 0.46 |
| ±0.063 mm | 0.34 | 0.92 | 0.29 |
| ±0.058 mm | 0.22 | 1.04 | 0.16 |
| ±0.049 mm | 0.12 | 0.99 | 0.10 |
| ±0.042 mm | 0.09 | 0.63 | 0.09 |

- **Belt tension matters.** Loosening the belts moved the cut-off from about ±0.065 mm to about ±0.04 mm; tightening them put it back. Two later checks, after changes the owner did not describe, matched the tightened column.
- **Motor current matters.** With the X/Y current lowered and then restored, the cut-off was ±0.065 mm at 1.35 A, ±0.08 mm at 1.0 A and about ±0.10 mm at 0.7 A. X at 0.7 A still followed.
- **Position matters.** With the belts tight, the same sweep at five places along Y (X 185) gave, at ±0.058 mm: 0.39 at Y 60, 0.31 at Y 120, 0.24 at Y 185, 0.60 at Y 250 and 0.61 at Y 310. The sticking is worst mid-travel. A repeat at the centre matched.
- **Cause not found.** The friction is specific to the gantry's travel along Y. Rail alignment, beam squareness and lubrication were discussed and not settled.

**Resonances and saved shapers.**

| Axis | Peaks seen | Saved on 2026-11-24 | Residual vibration |
|---|---|---|---|
| X | 57.7 and 63.7 Hz together, then each alone, across three full sweeps | mzv 61.0 Hz (was 63.2) | 0.0–1.8% across the three |
| Y | 40.9 Hz as found, 38.0 Hz with loose belts, about 45.5 Hz with tight belts | ei 42.4 Hz (was mzv 104.4) | 0.0–1.2% across the three |

- Y's resonance only shows with a stronger shake than the config uses: `ACCEL_PER_HZ=100` as found and with loose belts, 150 with tight belts. The tight-belt measurement is rough, because Y half sticks at 35 Hz even then.
- `ei` on Y smooths more than `mzv`. Its fit suggests keeping acceleration at or below about 3300, and `max_accel` is 5000, so Y corners may come out slightly rounder. With looser belts, mzv near 40 Hz fits again.
- Belt balance was never measured. The diagonal sweeps were only run at the configured strength, where they just show X's peaks.

**Fast-move test, no filament, belts tight:** 3 loops at 150 mm/s and 2500 mm/s², then 5 loops at 300 mm/s and 5000 mm/s², re-homing after each stage. The home position moved by 0.08 mm of belt at most, and one tooth is 2 mm, so no teeth skipped. The loose setting did not get this test.

X's home position moved by 0.3–0.45 mm between some pairs of homings and by under 0.1 mm between others. Not investigated.

Raw sweeps are on the host in `~/resonance-2026-11-23/` and `~/resonance-2026-11-24-*/`.

## Open items

- **It has not printed.** Everything below is unjudged until it does. Start with the 20 mm cube thebrain uses as its baseline.
- **Belts.** They were left at an unmeasured tension on 2026-11-24, tight enough that Y's dead band is about ±0.07 mm. ZeroG's figure is 110–120 Hz on the 150 mm span; see [mercury-one-motion.md](mercury-one-motion.md). Re-measure both shapers after any change.
- **Y dead band of about ±0.07 mm.** thebrain prints well at ±0.04 mm; whether ±0.07 mm shows is unknown. The same file lists what would reduce it.
- **Main board temperature.** The board's own sensor reads 85–88°C in every session long enough to warm up, in 2025 and now, and reaches it within 15 minutes with only the motors energised. thebrain's identical board reads about 40°C at the same motor current, so this is a cooling problem on this machine. Check that the case fan spins and blows across the drivers.
- **Intermittent `Communication timeout during homing`.** `multi_mcu_trsync_timeout` is raised to 0.05 s as a mitigation; see "Homing timeout" above. No timeout in one print start and roughly thirty homing moves since, but the fault is rare. The causes behind it are still open: the main board's serial link corrupts data while the heaters are on, and the LED updates fail in bursts.
- Neopixel update errors, as on thebrain: about 4,500 in the first 45 minutes of a day.
- `switch_offset` was tuned for the old probe; check the first layer.
- Where the probe pin runs off the plate on the right and back edges is not known. Find out before any full mesh.
- Pull the repo to pick up the removal of the dead `COMPUTE_MESH_PARAMETERS` and `DOCK_PROBE` calls (2026-11-25). The same pull also brings `min_power` in place of the deprecated `off_below` in `[fan]`, which removes the start-up warning.

## Before powering on

- Check by eye that the probe is sitting in its dock and the bed is clear.
- Nothing moves at power-on (`startupinit` is off). The first `G28` lowers the bed 20 mm before homing.

## Kalico migration, 2026-11-23

Done the same way as [thebrain's](thebrain.md#kalico-migration), a day later. Read that section for the behaviour changes; this one records what was different here.

### Dry run

Kalico `v2026.11.00` in a separate clone and Python environment on the host, beside the live install.

| Check | Result |
|---|---|
| Python packages | Installed in 27 s from prebuilt wheels |
| Firmware for all three MCUs, from the saved build configs | Built with the existing toolchain |
| This printer's `printer.cfg`, loaded offline | Loads once `led_effect` is linked into `klippy/plugins`. It also accepts `[danger_options] multi_mcu_trsync_timeout`. |
| Macros run offline: homing, `TEST_SPEED`, `HEAT_SOAK`, filament load and unload, `WIPE_LINE`, LED and general commands, pause, resume, cancel | All complete |
| `PRINT_START`, a square, pause, resume, `PRINT_END`, simulated with probing switched off | Completes |

### What was done

1. Full copy of the live install taken first (see below).
2. `~/klipper` repointed at the Kalico repository and checked out at tag `v2026.11.00`. The old `master` branch is still in the checkout.
3. Python packages updated from Kalico's requirements file.
4. `led_effect` link moved from `klippy/extras/` to `klippy/plugins/`.
5. Firmware built from the saved build configs and flashed: mainboard with `scripts/flash-sdcard.sh`, toolhead board over CAN with `flash_can.py`, host MCU by copying the built program to `/usr/local/bin/klipper_mcu` and restarting `klipper-mcu`.
6. `[update_manager klipper]` with `channel: stable` added to the host's `moonraker.conf`.

Things that differed from thebrain:

- **`sudo` needs the account password on this host.** It was used once, for the host MCU step. Everything else ran as the normal user, with the Klipper service stopped and started through Moonraker.
- **The mainboard's SD card is unreliable.** The first two flash attempts failed with `FR_NO_FILESYSTEM`, although the card (a 32 GB card, FAT32, holding the February 2025 `FIRMWARE.CUR`) is fine when it answers. A read-only test then showed 60 failed reads out of 208 in one run and none in the next two. No read returned wrong data. The third flash attempt uploaded, verified and flashed normally. Expect to retry; if an upload ever fails part-way, remove `firmware.bin` from the card before the board next restarts, because the bootloader flashes whatever file is there.
- **One file in the old Klipper tree was corrupt on disk**: a block of `lib/stm32h7/include/stm32h747xx.h` (not used by any board here) held different text from what git has. Git did not notice because the file's timestamp was unchanged. It was restored from git. The other 2,531 tracked files matched. This suggests the drive lost a write at some point, probably in an unclean power-off; a filesystem check would be worth doing.
- **Restarting Moonraker switches the relay off**, because the power device starts in the off state.

### Backup and rollback

`~/backups/pre-kalico-2026-11-23/` on the host holds the `klipper` tree, `klippy-env`, the config folder, the service files, the old host MCU program, and Danger Klipper firmware images for the mainboard and toolhead board built from the installed source. It is on the same drive as the install.

To roll back:

1. Stop the `klipper` service.
2. Replace `~/klipper` and `~/klippy-env` with the copies from the backup.
3. Flash the mainboard from the restored tree: `./scripts/flash-sdcard.sh -f <backup>/firmware/danger-3fcbc0b4-btt-skr-mini-e3-v3.bin -b 500000 /dev/ttyAMA0 btt-skr-mini-e3-v3`.
4. Flash the toolhead board: `python3 ~/CanBoot/scripts/flash_can.py -i can0 -u <uuid from printer-pinky.cfg> -f <backup>/firmware/danger-3fcbc0b4-mellow-fly-sht42.bin`.
5. Put the host MCU back: copy `<backup>/firmware/danger-3fcbc0b4-klipper_mcu` to `/usr/local/bin/klipper_mcu` (needs `sudo`) and restart `klipper-mcu`.
6. Remove the `[update_manager klipper]` block from `moonraker.conf` and start the `klipper` service.

### Checks afterwards

| Check | Kalico | Danger Klipper, same day |
|---|---|---|
| Start | Ready, all three MCUs on `v2026.11.00`. Only warning: `off_below` is deprecated. | Ready, same warning |
| Homing | Completes, parks at 388,85 Z20 | Same |
| Probe repeatability, bed centre, 10 samples | Range 0.015–0.019 mm, σ 0.004–0.006 mm. Median 7.223 after tilt adjust. | Range 0.018–0.019 mm, σ 0.005–0.007 mm. Medians 7.219–7.234. |
| Gantry tilt | 3 passes standalone (0.040 → 0.013 → 0.001 mm), 2 inside the print start | 4 passes each time, starting from 0.82–0.87 mm |
| `CALIBRATE_Z`, cold | -0.336 and -0.346 mm (probe 7.259, 7.257; switch 12.510, 12.523; nozzle 5.385, 5.390) | -0.336 mm (probe 7.256, switch 12.481, nozzle 5.358) |
| `CALIBRATE_Z`, hot, inside the print start | -0.294 mm (probe 7.328, switch 12.464, nozzle 5.312) | -0.297 mm (probe 7.316, switch 12.459, nozzle 5.316) |
| Air print: `PRINT_START` | About 6.5 minutes from cold, adaptive 3×3 mesh | About 7 minutes |
| Pause, resume, cancel | Parks at X390 Y385, 15 mm up; resumes; cancel drops both heater targets and parks | Same |
| Power-off after cancel | Relay cut 424 s later | 395 s |
| Timing or communication errors | None. The homing timeout did not occur in one print start and the seven homing and probing runs before it. | One homing timeout in two print starts |
| Main board serial link, with heaters on | 537 bytes resent, 220 invalid in about 10 minutes | 941 resent, 279 invalid in 9 minutes |
| Neopixel update errors | Still present: 3,402 in 16 minutes | About 4,500 in 45 minutes |
| Main board temperature | 84°C after 16 minutes | 85–86°C |

- The bed started this session about 0.56 mm low at the centre but nearly level (0.04 mm across the tilt points), where the two earlier power-ons had found it 0.82–0.87 mm out of level. So what the bed does while the Z motors are off is not the same every time.
- The serial link noise, the LED update failures and the board temperature are unchanged by the migration. They are hardware or wiring matters.
- A false emergency stop happened during testing, and it was the test script's fault: the Z watchdog was run around a `G28` on an unhomed printer, where the reported Z is meaningless. The watchdog now ignores Z until it is homed. A firmware restart cleared it.
- Not yet done on Kalico here: a real print, a pause held past the idle timeout, and an unused printer powering itself off.

