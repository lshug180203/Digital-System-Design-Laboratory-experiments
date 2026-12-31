# Terasic DE2-115 FPGA Hardware Test Procedure (Lab 2)

## Physical Hardware Availability Notice
- **JTAG Probe (`jtagconfig` / `quartus_pgm -l`):** `No JTAG hardware available` (`usb_blaster_detected: false`).
- **Physical Board Testing:** **NOT PERFORMED** on this host. All 7 verified `.sof` bitstreams (`quartus/bitstreams/lab2_ex1.sof` .. `lab2_bonus_countdown.sof`) are compiled and ready for USB-Blaster download when connected to a DE2-115 kit (`RUN/PROG` switch in `RUN`).

## Checkpoint Verification Procedures (`STUDENT_ID = 16'h2082`)
1. **CP1 (`lab2_ex1.sof`):** Verify `HEX7..HEX4 = 2082`. Set `SW[15:0] = 0x0000, 0x1234, 0xABCD` (`A b C d`), `0x0F96`; toggle `SW[17] = 1` to confirm `HEX3..HEX0` blank while `2082` remains lit.
2. **CP2 (`lab2_ex2.sof`):** Set `A = SW[3:0]`, `B = SW[7:4]`, `op = SW[10:8]`. Verify all 12 manual rows on `HEX6, HEX4, HEX2, HEX0` and `LEDG[3:0] = {N, V, C, Z}` (notably `7+1 -> Y=8, NVCZ=1100` and `8-1 -> Y=7, NVCZ=0110`).
3. **CP3 (`lab2_ex3.sof`):** Using `KEY[0]` as manual clock and `KEY[1]` as `rst_n`, verify `LEDR[0]` latch transparency (`SW[1]=1`) vs hold (`SW[1]=0`), immediate async reset on `LEDR[1]` & `HEX1..0` vs clocked sync reset on `LEDR[2]`, and `SW[2]` load enable for `0xA5`.
4. **CP4 (`lab2_ex4.sof`):** Press `KEY[3]` (`00:00`, `HEX7..4 = 2082`), set `SW[0]=1` (1 Hz count + `LEDG[0]` blink), test pause (`SW[0]=0`), sync clear (`KEY[0]`), and `SW[17]=1` fast mode wrapping `59:59 -> 00:00`.
5. **CP5 (`lab2_ex5.sof`):** Verify Knight Rider bounce on `LEDR[17:0]` across `SW[1:0] = 00..11` (`2, 5, 10, 20 Hz`), LFSR sequence `01, 02, 04, 08, 11, 23, 47, 8E...` on `HEX1..0`, and `KEY[1]` zero-seed replacement (`0x00 -> 0x01`).
6. **CP6 (`lab2_ex6.sof`):** Repeat CP4 on the mixed Verilog + VHDL stopwatch and verify identical `MM:SS` behavior.
7. **Bonus (`lab2_bonus_countdown.sof`):** Set `SW[15:0] = 16'h0105`, press `KEY[1]` to load `01:05`, set `SW[0]=1` (`SW[17]=1` fast), observe borrow `01:00 -> 00:59` and `LEDR[17:0]` flashing alarm at `00:00`; toggle `SW[16]=1` and vary `SW[8:1]` to demonstrate smooth 256-level PWM LED dimming.
