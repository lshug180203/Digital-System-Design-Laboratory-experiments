# DE2-115 Hardware Verification Record (`hardware_evidence/`)

## 1. JTAG Hardware Detection Status

Physical hardware detection was executed via the `quartus-fpga-assistant` programmer tool (`quartus_program`, `action="detect"`) using `jtagconfig.exe` and `quartus_pgm.exe -l` from Quartus Prime Lite `24.1std.0 Build 1077`:

- **Tool Status:** `no_hardware` (`usb_blaster_detected: false`, `jtagconfig.exe` return code `4`: `"No JTAG hardware available"`)
- **Physical Board Tests Status:** **`NOT PERFORMED`** (no physical Terasic DE2-115 board / USB-Blaster cable was connected to the workstation during automated execution; per safety and academic integrity rules, no hardware observation or board photograph is fabricated).

## 2. Generated & Verified FPGA Programming Bitstreams (Ready for Download)

Both DE2-115 Cyclone IV E (`EP4CE115F29C7`) bitstreams were synthesized, fitted, assembled, and timing-verified (`Fmax > 50 MHz` at Slow 1200mV 85C, 106/106 pins matched against `DE2_115_pin_assignments.csv`):

1. **Experiment 5 Base Processor (`memfile.dat` + `fib.dat`):**
   - Bitstream: `../quartus/output_files/lab8.sof` (`3,541,727` bytes)
   - Slow 1200mV 85C `Fmax`: **`50.28 MHz`** (`Setup Slack = +0.111 ns`, `Hold Slack = +0.401 ns`)
   - Board Top-Level Simulation (`tb_lab8_top`): **`PASS` (`0 errors`)**
2. **Experiment 6 Extended Processor (`memfile.dat` + `test_ext.dat` with `bne` & `ori`):**
   - Bitstream: `../quartus/exp6_board/output_files/lab8_exp6.sof` (`3,541,742` bytes)
   - Slow 1200mV 85C `Fmax`: **`50.89 MHz`** (`Setup Slack = +0.350 ns`, `Hold Slack = +0.402 ns`)
   - Extended Board Top-Level Simulation (`tb_lab8_top_exp6`): **`PASS` (`0 errors`; word 21 = `0x0000000F`, word 22 = `0x000080F1`)**

## 3. Procedure When Connecting Physical DE2-115 Hardware

When the Terasic DE2-115 board is connected via USB-Blaster (with `RUN/PROG` switch set to `RUN`):

1. **Program Experiment 5 (`lab8.sof`):** Open Quartus Programmer (`Tools -> Programmer`), select `USB-Blaster`, load `quartus/output_files/lab8.sof`, and click **Start**.
2. **Single-Step `memfile.asm` (Table 22):**
   - Set `SW12 = 0` (`memfile.dat`), `SW17 = 0` (step mode), `SW15-13 = 001` (show `instr`).
   - Press **`KEY1`** (reset: `PC = 0x00000000`, `LEDG0 = 0`), then press **`KEY0`** 16 times while verifying `LEDR[11:9]` and `LEDR[8:0]` against Table 22.
   - Confirm **`LEDG0` (`PASS`)** turns ON after step 16 (`PC = 0x44`, `sw $2, 84($0)`), check `SW15-13 = 101` with `SW10-5 = 010101` (word 21) $\rightarrow$ `00000007`, and inspect registers `$2=7, $3=0000000C, $4=1, $5=0000000B, $7=7` (`SW15-13 = 100`, `SW4-0 = reg`).
   - Save board photographs (`pass_led_memfile.jpg`, `lw_beq_control_leds.jpg`) into this `hardware_evidence/` folder.
3. **Run `fib.asm` (Table 23):**
   - Set `SW12 = 1` (`fib.dat`), press **`KEY1`** (reset latches `prog <= SW12`), set `SW17 = 1`, `SW16 = 0` (2 Hz) or `1` (50 Hz).
   - Verify **`LEDG7` (`halted`)** lights at `end: j end`, `SW15-13 = 101` shows `word 10 = 00000037` (55) and `word 15 = 00000262` (610), and `SW15-13 = 100`, `SW4-0 = 10000` (`$s0`) shows `000003DB` (987). Save photo (`fib_s0_03db.jpg`).
4. **Program Experiment 6 (`lab8_exp6.sof`):**
   - Program `quartus/exp6_board/output_files/lab8_exp6.sof`, set `SW12 = 1` (`test_ext.dat`), press **`KEY1`**, run (`SW17 = 1`), and verify `SW15-13 = 101` shows **`word 21 = 0000000F`** and **`word 22 = 000080F1`**.
