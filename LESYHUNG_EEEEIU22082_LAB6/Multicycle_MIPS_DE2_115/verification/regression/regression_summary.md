# Complete Regression Verification Summary

**Primary Simulator:** Questa Intel Starter FPGA Edition-64 `vsim` 2024.3 (2024.09 Sep 10 2024)  
**Secondary Reference Simulator:** Icarus Verilog 12.0 (`iverilog -Wall` + `vvp`)  
**Total Testbenches Executed:** 26 / 26 PASS in BOTH QuestaSim and Icarus Verilog (0 Errors)

| # | Lab | Testbench | DUT | Expected Result | Actual Result (QuestaSim 2024.3 & Icarus 12.0) | Status |
|---:|---|---|---|---|---|---|
| 1 | 0 | `tb_hex7seg_debounce` | `hex7seg`, `debounce` | All 16 active-low digits + glitch rejection + stable accept, 0 errors | `hex7seg_debounce: 0 errors -> PASS` | **PASS** |
| 2 | 1–2 | `tb_building_blocks_wave` | `flopenr`, `mux4`, `signext`, `sl2` | Combined Lab 1 & Lab 2 functional & waveform check, 0 errors | `building_blocks_wave: 0 errors -> PASS` | **PASS** |
| 3 | 1 | `tb_mux2` | `mux2 #(4)` | 512/512 exhaustive tests, 0 errors | `mux2: 512 tests, 0 errors -> PASS` | **PASS** |
| 4 | 1 | `tb_mux3` | `mux3 #(4)` | 16,384/16,384 exhaustive tests (incl. `s=11->d2`), 0 errors | `mux3: 16384 tests, 0 errors -> PASS` | **PASS** |
| 5 | 1 | `tb_mux4` | `mux4 #(4)` | 262,144/262,144 exhaustive tests, 0 errors | `mux4: 262144 tests, 0 errors -> PASS` | **PASS** |
| 6 | 1 | `tb_signext_sl2` | `signext`, `sl2` | 65,536/65,536 exhaustive 16-bit immediates, 0 errors | `signext + sl2: 65536 tests, 0 errors -> PASS` | **PASS** |
| 7 | 2 | `tb_flopr` | `flopr #(32)` | Async reset, rising-edge load, hold between edges, 0 errors | `flopr: 0 errors -> PASS` | **PASS** |
| 8 | 2 | `tb_flopenr` | `flopenr #(32)` | Reset, load (`en=1`), hold (`en=0`), async reset, 0 errors | `flopenr: 0 errors -> PASS` | **PASS** |
| 9 | 3 | `tb_alu` | `alu` | 20 vectors (16 baseline + 4 signed-overflow SLT), 0 errors | `alu: 20 vectors, 0 errors -> PASS` | **PASS** |
| 10 | 3 | `tb_aludec` | `aludec` | All 7 ALUOp/funct truth-table rows, 0 errors | `aludec: 0 errors -> PASS` | **PASS** |
| 11 | 4 | `tb_regfile` | `regfile` | 32 writes, dual-port readback, `$0=0`, `we3=0` hold, 0 errors | `regfile: 0 errors -> PASS` | **PASS** |
| 12 | 5 | `tb_mem` | `mem` | Program words 0–3 intact, data words 20–29 R/W, 0 errors | `mem: 0 errors -> PASS` | **PASS** |
| 13 | 6 | `tb_dp_fetch` | `dp_fetch` | 4 alternating FETCH/HOLD cycles, IR & PC exact, 0 errors | `dp_fetch: 0 errors -> PASS` | **PASS** |
| 14 | 7 | `tb_dp_rtype` | `dp_rtype` | 8 R-type/addi instructions, 32 cycles, `$2..$7` match golden | `dp_rtype: 32 cycles, 0 errors -> PASS` | **PASS** |
| 15 | 8a | `tb_dp_mem` | `dp_mem` | 8 instructions (`lw/sw`), 34 cycles, `Mem[80]=12,[84]=7,[88]=5` | `dp_mem: 34 cycles, 0 errors -> PASS` | **PASS** |
| 16 | 8b | `tb_dp_full` | `datapath` | 16 instructions, 62 cycles, `Mem[84]=7`, `$1..$7` golden | `16 instructions, 62 cycles; mem[84] = 7 -> PASS` | **PASS** |
| 17 | 9 | `tb_maindec_manual` | `maindec` | `lw` sequence `S0→S1→S2→S3→S4→S0`, exact 16-bit outputs | Exact trace verified (`20ns..70ns`) | **PASS** |
| 18 | 9 | `tb_maindec` | `maindec` | All 7 paths (`lw,sw,R,beq,addi,j,bne`), 26 cycles, 0 errors | `maindec FSM: 0 errors -> PASS` | **PASS** |
| 19 | 9 | `tb_controller` | `controller` | `pcen` & `alucontrol` for fetch, decode, `beq`, `sub`, `bne` | `controller: 0 errors -> PASS` | **PASS** |
| 20 | 10 | `tb_top_manual` | `top` | `Mem[84] <- 7` at cycle 62 | `Wrote 7 to address 84 after 62 cycles - expected value 7` | **PASS** |
| 21 | 10 | `tb_top +cov` (`main`) | `top` + `mips_monitor` | 16 instr, 62 cyc, CPI=3.875, 12/12 base states, 17/17 trans | `0 errors -> PASS: all instructions work` | **PASS** |
| 22 | 0–5,9 | `tb_lab_demos` | `lab_demos` (0,1,2,3,4,5,9) | All 7 interactive FPGA exercises verified | `lab demos: 0 errors -> PASS` | **PASS** |
| 23 | 11 | `tb_cpu_board` | `cpu_board` | STEP (4 presses, `R[2]=5`), RUN (62 cyc, `done=1`), 0 errors | `cpu_board: done LED = 1, 0 errors -> PASS` | **PASS** |
| 24 | 11 | `tb_top_de2_115` | `top_de2_115` | Reset, 16 STEP presses, all 8 `sel` modes, `HEX7..0`, RUN `done=1` | `top_de2_115: done=1, 0 errors -> PASS` | **PASS** |
| 25 | 12 | `tb_top +cov` (`bne_test`) | Extended `top` + `mips_monitor` | 26 instr, 97 cyc, CPI=3.730, 13/13 states, 19/19 trans | `0 errors -> PASS: all instructions work` | **PASS** |
| 26 | 12 | `tb_bne_edge_and_fpga` | `top_de2_115` (`bne_fpga`), `lab_demos(9)`, `controller`+`alu` | `bne_fpga` STEP+RUN (`done=1`, `$3=10`, `M[84]=7`), Lab 9 `bne`, signed-ovf edges | `bne_edge_and_fpga: done=1, 0 errors -> PASS` | **PASS** |

Complete unfiltered transcripts are archived in `simulation/questa/logs/` and `simulation/iverilog/logs/`.
