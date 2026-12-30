# DSD Lab 5 — Master Regression & Quartus FPGA Synthesis Record

## 1. Dual-Simulator Full Regression Summary (Section 6)

- **Simulators Verified:**
  1. **Questa Intel Starter FPGA Edition-64 `2024.3`** (`simulation/questa/run_all.do`, `0` `vlog` errors, `0` `vlog` warnings; `31` per-test transcripts + `9` waveform `.wlf` databases in `simulation/questa/logs/`).
  2. **Icarus Verilog `12.0`** (`-g2005 -Wall`, `0` compiler warnings across all `31` targets).
- **Starter Testbench / Golden Model Integrity:** `0` modifications to any starter file in `lab8/tb/` or `lab8/prog/mipsasm.py` or `lab8/prog/*.{asm,dat,lst,tv,txt}`.
- **Remaining `// TODO` lines in `lab8/`:** **`0`** (all 19 `// TODO` lines across 11 Verilog files resolved).

| # | Questa Log File | Testbench / Program | Architecture | Expected | Actual Result | Status |
|---:|---|---|---|---|---|---|
| 1 | `ex1_tb_mux2.log` | `tb_mux2` | `work_base` | `512 tests, 0 errors` | `mux2: 512 tests, 0 errors -> PASS` | **PASS** |
| 2 | `ex1_tb_adder.log` | `tb_adder` | `work_base` | `1004 tests, 0 errors` | `adder: 1004 tests, 0 errors -> PASS` | **PASS** |
| 3 | `ex1_tb_signext.log` | `tb_signext` | `work_base` | `0 errors` | `signext/sl2: 0 errors -> PASS` | **PASS** |
| 4 | `ex1_tb_flopenr.log` | `tb_flopenr` | `work_base` | `0 errors` | `flopr/flopenr: 0 errors -> PASS` | **PASS** |
| 5 | `ex1_tb_regfile.log` | `tb_regfile` | `work_base` | `0 errors` | `regfile: 0 errors -> PASS` | **PASS** |
| 6 | `ex1_tb_alu.log` | `tb_alu` | `work_base` | `16 vectors, 0 errors` | `alu: 16 vectors, 0 errors -> PASS` | **PASS** |
| 7 | `ex1_tb_aludec.log` | `tb_aludec` | `work_base` | `0 errors` | `aludec: 0 errors -> PASS` | **PASS** |
| 8 | `ex1_tb_maindec.log` | `tb_maindec` | `work_base` | `0 errors` | `maindec: 0 errors -> PASS` | **PASS** |
| 9 | `ex1_tb_mem.log` | `tb_mem` | `work_base` | `0 errors` + 18 ROM words | `dmem: 0 errors -> PASS` (18 words match) | **PASS** |
| 10 | `ex2_tb_controller.log` | `tb_controller` | `work_base` | `11 rows, 0 errors` | `controller: 11 rows, 0 errors -> PASS` | **PASS** |
| 11 | `ex3a_tb_fetch.log` | `tb_fetch` | `work_base` | 10 cycles = Table 12 | Exact match (`PC = 0,0,0,4,8,c,10,14,18,1c`) | **PASS** |
| 12 | `ex3b_tb_top_prog_b_alu.log` | `tb_top` (`prog_b_alu`) | `work_base` | `11 instructions, 0 errors` | `prog_b_alu: 11 instructions checked, 0 errors -> PASS` | **PASS** |
| 13 | `ex3c_tb_top_prog_c_mem.log` | `tb_top` (`prog_c_mem`) | `work_base` | `11 instructions, 0 errors` | `prog_c_mem: 11 instructions checked, 0 errors -> PASS` | **PASS** |
| 14 | `ex3d_tb_top_prog_d_branch.log` | `tb_top` (`prog_d_branch`) | `work_base` | `46 instructions, 0 errors` | `prog_d_branch: 46 instructions checked, 0 errors -> PASS` | **PASS** |
| 15 | `ex4_tb_top_manual.log` | `tb_top_manual` | `work_base` | `Wrote 7 to address 84` | `Wrote 7 to address 84 - compare with the expected value 7` | **PASS** |
| 16 | `ex4_tb_top_memfile.log` | `tb_top` (`memfile`) | `work_base` | `16 instructions, 0 errors` | `memfile: 16 instructions checked, 0 errors -> PASS` | **PASS** |
| 17 | `ex4_tb_top_fib.log` | `tb_top` (`fib`) | `work_base` | `119 instructions, $s0=0x3db` | `fib: 119 instructions checked, 0 errors -> PASS` | **PASS** |
| 18 | `ex5_tb_lab8_top.log` | `tb_lab8_top` | `work_base` | `0 errors` | `lab8_top: 0 errors -> PASS` | **PASS** |
| 19 | `ex6_tb_controller_x.log` | `tb_controller_x` | `work_exp6` | `11 rows, 0 errors` | `controller (Exp. 6): 11 rows, 0 errors -> PASS` | **PASS** |
| 20 | `ex6_tb_topx_test_ext.log` | `tb_top` (`test_ext`) | `work_exp6` | `22 instructions, 0 errors` | `test_ext: 22 instructions checked, 0 errors -> PASS` | **PASS** |
| 21 | `ex6_tb_topx_lab6_prog1.log` | `tb_top` (`lab6_prog1`) | `work_exp6` | `11 instructions, 0 errors` | `lab6_prog1: 11 instructions checked, 0 errors -> PASS` | **PASS** |
| 22 | `ex6_tb_topx_lab6_prog2.log` | `tb_top` (`lab6_prog2`) | `work_exp6` | `9 instructions, 0 errors` | `lab6_prog2: 9 instructions checked, 0 errors -> PASS` | **PASS** |
| 23 | `ex6_tb_topx_memfile.log` | `tb_top` (`memfile`) | `work_exp6` | `16 instructions, 0 errors` | `memfile: 16 instructions checked, 0 errors -> PASS` | **PASS** |
| 24 | `ex6_tb_lab8_top_exp6.log` | `tb_lab8_top_exp6` | `work_exp6` | `w21=0xF, w22=0x80F1` | `lab8_top_exp6: 0 errors -> PASS` | **PASS** |
| 25 | `ex6_tb_top_base_lab6_expected_fail.log` | `tb_top` (`lab6_prog1`) | `work_base` | Fail at cycle 7 (`bne`) | `ERROR cycle 7 pc=0000001c: X controls` | **PASS (Expected Fail)** |
| 26 | `bonus_tb_controller_bonus.log` | `tb_controller_bonus` | `work_bonus` | `18 rows, 0 errors` | `controller (Bonus): 18 rows, 0 errors -> PASS` | **PASS** |
| 27 | `bonus1_tb_top_andi_slti.log` | `tb_top` (`bonus1_andi_slti`) | `work_bonus` | `16 instructions, 0 errors` | `bonus1_andi_slti: 16 instructions checked, 0 errors -> PASS` | **PASS** |
| 28 | `bonus3_tb_top_jal_jr.log` | `tb_top` (`bonus3_jal_jr`) | `work_bonus` | `101 instructions, 0 errors` | `bonus3_jal_jr: 101 instructions checked, 0 errors -> PASS` | **PASS** |
| 29 | `bonus_reg_memfile.log` | `tb_top` (`memfile`) | `work_bonus` | `16 instructions, 0 errors` | `memfile: 16 instructions checked, 0 errors -> PASS` | **PASS** |
| 30 | `bonus_reg_fib.log` | `tb_top` (`fib`) | `work_bonus` | `119 instructions, 0 errors` | `fib: 119 instructions checked, 0 errors -> PASS` | **PASS** |
| 31 | `bonus_reg_test_ext.log` | `tb_top` (`test_ext`) | `work_bonus` | `22 instructions, 0 errors` | `test_ext: 22 instructions checked, 0 errors -> PASS` | **PASS** |

---

## 2. Quartus Prime Lite 24.1 Implementation Comparison (Section 7)

Full JSON tool outputs are stored in `quartus/quartus_build_results.json`.

| Metric | Experiment 5 (`quartus/lab8.qpf`) | Experiment 6 (`quartus/exp6_board/lab8_exp6.qpf`) |
|---|---|---|
| **Quartus Tool Version** | `24.1std.0 Build 1077 03/04/2025 SC Lite Edition` | `24.1std.0 Build 1077 03/04/2025 SC Lite Edition` |
| **Target Device** | Cyclone IV E `EP4CE115F29C7` | Cyclone IV E `EP4CE115F29C7` |
| **ROM Parameters (`PROG0` / `PROG1`)** | `memfile.dat` / `fib.dat` | `memfile.dat` / `test_ext.dat` |
| **Compile Status & Return Code** | `status = success`, `return_code = 0`, `0` errors | `status = success`, `return_code = 0`, `0` errors |
| **Inferred Latches (`10240`) / Truncations (`10230`)** | `0` latches / `0` truncations | `0` latches / `0` truncations |
| **Total Logic Elements (LEs)** | `5,602 / 114,480 (5%)` (`4,936` comb. LUTs) | `5,462 / 114,480 (5%)` (`4,770` comb. LUTs) |
| **Dedicated Logic Registers** | `3,187 / 114,480 (3%)` | `3,187 / 114,480 (3%)` |
| **Total Memory Bits / M9K Blocks** | `0 / 3,981,312 (0%)` / `0` M9K | `0 / 3,981,312 (0%)` / `0` M9K |
| **Total Pins** | `106 / 529 (20%)` | `106 / 529 (20%)` |
| **Slow 1200mV 85C `Fmax` (`CLOCK_50`)** | **`50.28 MHz`** (`Slack = +0.111 ns`, `Hold = +0.401 ns`) | **`50.89 MHz`** (`Slack = +0.350 ns`, `Hold = +0.402 ns`) |
| **Slow 1200mV 0C `Fmax` (`CLOCK_50`)** | **`54.64 MHz`** (`Slack = +1.697 ns`, `Hold = +0.353 ns`) | **`54.85 MHz`** (`Slack = +1.767 ns`, `Hold = +0.354 ns`) |
| **Fast 1200mV 0C Setup / Hold Slack** | `Setup = +9.742 ns` / `Hold = +0.181 ns` | `Setup = +9.918 ns` / `Hold = +0.183 ns` |
| **Critical Setup Path (Slow 85C)** | `pcreg|q[6] -> regfile:rf|rf[11][4]` (`19.792 ns`) | `pcreg|q[7] -> regfile:rf|rf[8][12]` (`19.566 ns`) |
| **Bitstream Output (`.sof`)** | `quartus/output_files/lab8.sof` (`3,541,727` B) | `quartus/exp6_board/output_files/lab8_exp6.sof` (`3,541,742` B) |
| **JTAG Hardware Detection** | `status = no_hardware` (`NOT PERFORMED`) | `status = no_hardware` (`NOT PERFORMED`) |
