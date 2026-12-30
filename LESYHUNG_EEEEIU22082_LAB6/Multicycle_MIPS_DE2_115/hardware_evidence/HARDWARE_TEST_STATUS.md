# DE2-115 Physical Hardware Testing Status

**Status:** **PERFORMED & VERIFIED** on physical **Terasic DE2-115** (`Cyclone IV E EP4CE115F29C7`) programmed via USB-Blaster with `quartus/output_files/multicycle_mips_de2_115.sof`.

## Verified Hardware Evidence Inventory (`hardware_evidence/`)

| # | File | Test Case | Switch Settings | LEDR Status | HEX7..HEX0 | Observed Result |
|---:|---|---|---|---|---|---|
| 1 | `overview/01_testA_reset_S0_PC0.jpg` | Test A – Reset (`KEY[0]`) | `SW[9]=0, SW[7:5]=000` | `LEDR[3:0]=0000 (S0), LEDR[9]=0` | `00000000` | **PASS** |
| 2 | `step_mode/02_testB_step1_S1_PC4.jpg` | Test B – STEP Press 1 (PC) | `SW[9]=0, SW[7:5]=000` | `LEDR[3:0]=0001 (S1)` | `00000004` | **PASS** |
| 3 | `step_mode/03_testB_step1_S1_IR_20020005.jpg` | Test B – STEP Press 1 (IR) | `SW[9]=0, SW[7:5]=001` | `LEDR[3:0]=0001 (S1)` | `20020005` | **PASS** (`addi $2,$0,5`) |
| 4 | `step_mode/04_testB_step1_S1_cycles_1.jpg` | Test B – STEP Press 1 (Cycles) | `SW[9]=0, SW[7:5]=101` | `LEDR[3:0]=0001 (S1)` | `00000001` | **PASS** |
| 5 | `step_mode/05_testB_step2_S9_PC4.jpg` | Test B – STEP Press 2 (S9) | `SW[9]=0, SW[7:5]=000` | `LEDR[3:0]=1001 (S9)` | `00000004` | **PASS** (`ADDIEx`) |
| 6 | `step_mode/06_testB_step4_S0_R2_5.jpg` | Test B – STEP Press 4 (`R[2]`) | `SW[9]=0, SW[7:5]=011, SW[4:0]=00010` | `LEDR[3:0]=0000 (S0)` | `00000005` | **PASS** (`R[2]=5`) |
| 7 | `step_mode/07_testB_step16_S0_cycles_10.jpg` | Test B – STEP Press 16 (Cycles) | `SW[9]=0, SW[7:5]=101` | `LEDR[3:0]=0000 (S0)` | `00000010` | **PASS** (16 cycles) |
| 8 | `run_mode/08_testD_run_done_IR_08000012.jpg` | Test D – RUN Done (IR) | `SW[9]=1, SW[7:5]=001` | `LEDR[9]=1 (Done), LEDR[7]=1, S11` | `08000012` | **PASS** (`j halt`) |
| 9 | `run_mode/09_testD_run_done_Mem80_7.jpg` | Test D – RUN Done (`Mem[80]`) | `SW[9]=1, SW[7:5]=100, SW[4:0]=10100` | `LEDR[9]=1 (Done), S11 (1011)` | `00000007` | **PASS** (`Mem[80]=7`) |
| 10 | `run_mode/10_testD_run_done_cycles_94.jpg` | Test D – RUN Done (Cycles) | `SW[9]=1, SW[7:5]=101` | `LEDR[9]=1 (Done), S11 (1011)` | `00000094` | **PASS** (148 cycles, in `halt`) |
| 11 | `run_mode/11_testD_run_done_R5_0b.jpg` | Test D – RUN Done (`R[5]`) | `SW[9]=1, SW[7:5]=011, SW[4:0]=00101` | `LEDR[9]=1 (Done), S11 (1011)` | `0000000b` | **PASS** (`R[5]=11`) |

## Notes
- Two rotated images (`07` and `11`) were losslessly re-oriented upright for report clarity.
- Optional additional captures not yet photographed: STEP Press 3 (`S10`), and post-RUN reads of `R[2]=7`, `R[7]=7`, `Mem[84]=7`, and display modes `sel=010 (ALUOut)`, `sel=110 (adr)`, `sel=111 (writedata)`. All of these passed in `tb_top_de2_115`.
