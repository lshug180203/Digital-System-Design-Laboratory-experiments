# Terasic DE2-115 Hardware Test Checklist (Lab Exercise 17)

> **Status:** Physically verified on Terasic DE2-115 (`EP4CE115F29C7`, bitstream `fpga/de2_115/output_files/de2_115.sof`, SHA-256 `926E98BE183E24AD3BE9A0A4FE82DBD815FEA1B56CBC4CB25E9BB12541B6EB33`). Upright photographs are archived in `results/hardware/photos/` and embedded as Figures 26–31 in `docs/Pipelined_RISCV_DSD_Lab_Report.docx`.

## Hardware Verification Table (`riscvtest64.txt`)
| # | Test Action / Switch Settings | Expected Display & LEDs | Observed on Board | Status |
|---|---|---|---|---|
| 1 | Press `KEY[0]` (Reset), `SW[10:0]=0` | `HEX = 0000` (`PCF=0`), `LEDR[9]=0`, `LEDG[0]=0` | `01_reset.jpg` (Fig. 26a): `PCF=00000000`, all LEDs off | PASS |
| 2 | Press `KEY[1]` once (Press 1), `SW[10]=1, SW[7:5]=001` | `InstrD = 00500113` (`addi x2,x0,5`) | `02_press1_instrd.jpg` (Fig. 26b): `HEX7..0=00500113`, `LEDG[6]=1` | PASS |
| 3 | Step to Press 4 (Cycle 5), `SW[10]=1, sel=000` | `PCF=0010`, `LEDR[6:5]=10` (`ForwardAE=10`) | `03_press4_forward.jpg` (Fig. 27a): `PCF=00000010`, `LEDR[6]=1` | PASS |
| 4 | Step to Press 10 (Cycle 11, taken `beq`) | `LEDR[1]=1` (`FlushD`), `LEDR[2]=1` (`FlushE`), `LEDR[6:5]=10` | Not photographed separately; `04_press13_postbranch.jpg` (Fig. 27b) confirms post-flush `InstrD=005203B3` (C14) and Figs. 28b/29a confirm `FlushD=FlushE=1` | Indirect |
| 5 | Step to Press 17 (Cycle 18, load-use stall & `sw M[96]=7`) | `LEDR[0]=1`, `LEDR[2]=1`, `LEDR[8]=1`, `PCF=0040` | `05_press17_stall_m96.jpg` (Fig. 28a): `PCF=00000040`, `LEDR[8,2,0]=1`, `LEDG[5,3,2]=1` | PASS |
| 6 | Step to Press 20 (Cycle 21, `jal` flush) | `LEDR[1]=1` (`FlushD`), `LEDR[2]=1` (`FlushE`), `PCF=0048` | `06_press20_jal_flush.jpg` (Fig. 28b): `PCF=00000048`, `LEDR[2,1]=1`, `LEDG[5,4]=1` | PASS |
| 7 | Step to Press 25 (Cycle 26, `sw M[100]=25`), `SW[10]=0, sel=010` | `LEDR[8]=1`, `ALUResultM=0064`, `FlushD=FlushE=1` | `07_press25_m100_store.jpg` (Fig. 29a): `HEX5=2, HEX4=5, HEX3..0=0064`, `LEDR[8,5,3,2,1]=1` | PASS |
| 8 | Completion latch (`SW[10]=0, sel=101`) | `LEDR[9]=1`, `LEDG[0]=1` (`done=1`), `cycles>=001A` | `08_done_cycles_002c.jpg` (Fig. 29b): `done=1` on `LEDR[9]` & `LEDG[0]`, `cycles=002C` (44)* | PASS |
| 9 | Inspect register `x2`: `SW[10]=1, sel=011, addr=00010` | `00000019` (decimal 25) | `09_reg_x2_19.jpg` (Fig. 30a): `HEX7..0=00000019`, `LEDG[7:6]=11` | PASS |
| 10 | Inspect register `x9`: `SW[10]=1, sel=011, addr=01001` | `00000012` (decimal 18) | `10_reg_x9_12.jpg` (Fig. 30b): `HEX7..0=00000012`, `LEDG[7:6]=11` | PASS |
| 11 | Inspect `Mem[96]`: `SW[10]=1, sel=100, addr=11000` (word 24) | `00000007` (decimal 7) | `11_mem96_7.jpg` (Fig. 31a): `HEX7..0=00000007`, `LEDG[8]=1` | PASS |
| 12 | Inspect `Mem[100]`: `SW[10]=1, sel=100, addr=11001` (word 25) | `00000019` (decimal 25) | `12_mem100_25.jpg` (Fig. 31b): `HEX7..0=00000019`, `LEDG[8]=1`* | PASS |
| 13 | Auto-run mode (`SW[9]=1, sel=000`) | `PCF` loops `0050 -> 0054 -> 0058` at ~2.98 Hz | `done=1` latched past cycle 26 at `002C` (Fig. 29b); live loop animation visual only | Partial |

*\*Notes:*
- `08_done_cycles_002c.jpg` was captured after advancing past cycle 26 to cycle 44 (`0x002C`) with `done=1` latched high.
- `12_mem100_25.jpg` was captured with `Mem[100]=0x19` retained in `dmem_dbg` (which has no reset port) across a soft `KEY[0]` reset when re-stopped at cycle 18 (`LEDR[8,2,0]` / `LEDG[5,3,2]` lit).
