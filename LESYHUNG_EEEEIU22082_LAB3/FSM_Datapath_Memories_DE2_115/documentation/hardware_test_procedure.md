# Terasic DE2-115 FPGA Hardware Test Procedure (Lab 3)

## Physical Hardware Availability Notice
- **JTAG Probe (`jtagconfig` / `quartus_pgm -l`):** `No JTAG hardware available` (`usb_blaster_detected: false`).
- **Physical Board Testing:** **NOT PERFORMED** on this host. All 7 verified `.sof` bitstreams (`quartus/bitstreams/lab3_ex1.sof` .. `lab3_bonus_lock.sof`) are compiled and ready for USB-Blaster download when connected to a DE2-115 kit (`RUN/PROG` switch in `RUN`).

## Checkpoint Verification Procedures (`EEEEIU22082`)
1. **CP1 (`lab3_ex1.sof`):** Press `KEY[3]` (`HEX1..0 = 00`, `HEX7..4 = 0000`). Press `KEY[1]` 5 times -> `HEX1..0 = 05` while `HEX7..4` grows by ~`0x02FA` per second held. Press `KEY[0]` to clear both.
2. **CP2 (`lab3_ex2.sof` & `lab3_ex2_vhd_top.sof`):** Enter the 11-bit stream `1,0,1,1,0,1,1,1,0,1,1` on `SW[0]` using `KEY[1]`. Observe `LEDG[1]` (Mealy) lighting *before* pressing `KEY[1]` on bits 4, 7, 11 and `LEDG[0]` (Moore `S4`) lighting *after* pressing `KEY[1]`, ending with `HEX5..4 = 03` and `LEDR[7:0] = 10111011`.
3. **CP3 (`lab3_ex3.sof`):** Verify the 22-second 6-phase cycle (`8, 2, 1, 8, 2, 1 s`), press `KEY[1]` at `HEX0 = 7` in state `0` to verify `LEDG[4]=1` and shortening to `2 s`, and test `SW[17]=1` (`10×` speed).
4. **CP4 (`lab3_ex4.sof`):** Press `KEY[3]` and observe `"HELLO dSd LAb3 - 00022082   "` scrolling across `HEX7..HEX0` at `1, 2, 4, 8` chars/s (`SW[1:0]`) and pausing when `SW[2]=1`.
5. **CP5 (`lab3_ex5.sof`):** With `SW[17]=0`, record `3C, A5, 81` via `SW[7:0]` + `KEY[1]`; flip `SW[17]=1` to verify `2 words/s` loop playback; append `0F`, fill to `len = 16` (`LEDG[2]=1`), then clear with `KEY[0]` and confirm `PLAY` is blocked when `len = 0`.
6. **Bonus (`lab3_bonus_lock.sof`):** Enter `2, 0, 8, 2` via `SW[3:0]` + `KEY[1]` (or debounced `SW[16]`) -> `LEDG[8]=1` unlocks; flip `SW[17]=1` to program a new 4-digit code; enter 3 wrong codes to verify `LEDR[17]=1` alarm lockout.
