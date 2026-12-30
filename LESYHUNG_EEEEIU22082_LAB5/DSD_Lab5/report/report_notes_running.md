# DSD Lab 5 — Complete Progressive Report Notes (Stages 0 – 10 Completed)

> **Policy:** Maintained stage-by-stage per Section 8 & Section 10 of the Master Prompt. Only genuinely missing user/physical-GUI items (`Student Name/ID/Group/Date`, manual GUI PNG waveform exports from `.wlf`/`.do`, physical DE2-115 board photos when `jtagconfig` reported `No JTAG hardware available`, and student's personal hardest-bug note) remain marked `[PENDING]` / `NOT PERFORMED`.

---

## 0. Cover & Administrative Metadata
- **Report Title:** Digital System Design Laboratory — Lab 5: Single-Cycle MIPS Microprocessor Design Using Verilog on the DE2-115 FPGA Kit
- **Naming Convention Note:** Starter files retain `lab8` (`lab8/`, `lab8_top`, `lab8_board.v`, `lab8.sdc`); report text refers to **Lab 5** (`[PENDING — Confirm cover/archive label with TA]`).
- **Student Name / ID / Group / Date:** `[PENDING — Student entry]`
- **TA Signatures (CP1–CP6):** Left blank per Section 8.

---

## 1. Completed & Verified Stages Summary

1. **Stage 0 & Section 3 — Backup & Source Analysis:**
   - `original_backup/` (118 pristine files from `DSD_Lab5_student_files.zip`, SHA-256 verified; `DSD_Lab5_instructor_solutions.zip` completely untouched).
   - `documentation/source_code_analysis.md` & `simulation/questa/logs/baseline_starter_verification.log`.
2. **Pre-Lab Questions (1–6):**
   - Full derivations, hex translations (`0x2067FFF7`, `0x00E22025`, `0xAC670044`, `0x10800001`), Table 8 truth table, `lw $2, 80($0)` active path, `beq` target (`0x28`), `dmem` `a[7:2]` word addressing (`0x57 -> word 21 / 0x54`), and `memfile.asm` Cycles 0–7 recorded in `documentation/prelab_and_checkpoints_summary.md` and Section 2 of `DSD_Lab5_Report.docx` / `.pdf`.
3. **Experiment 1 (CP1 — Building Blocks):**
   - Completed `rtl/regfile.v`, `rtl/alu.v`, `rtl/aludec.v`, `rtl/maindec.v`.
   - All 9 unit testbenches PASS (`0` errors, `0` warnings in `vlog` and `iverilog -g2005 -Wall`).
   - Isolated Bug Experiment (Ex1 Q1: Lecture 9 `slt` without `ovf`) executed on a temporary copy (`simulation/questa/logs/bug_exp1_alu_slt_no_ovf.log`): Vectors `#14` and `#15` FAIL in `tb_alu`, while `memfile.asm` still PASSES 16/16 cycles.
4. **Experiment 2 (CP2 — Controller):**
   - Completed `rtl/controller.v` (`assign pcsrc = branch & zero;`).
   - `tb_controller` PASS (`11 rows, 0 errors -> PASS`).
5. **Experiment 3 (CP3 — Datapath Steps A–D):**
   - Completed `rtl/datapath.v` (`rf` with `.we3(regwrite & en)`, `wrmux`, `se`, `srcbmux`, `alu`, `resmux`, `immsh`, `pcadd2`, `pcbrmux`, `pcmux`).
   - `tb_fetch` matches Table 12 (10 cycles); `prog_b_alu` (11), `prog_c_mem` (11), `prog_d_branch` (46) all PASS (`0` errors).
6. **Experiment 4 (CP4 — Complete Processor):**
   - `tb_top_manual` prints all 16 Table 18 rows ending with `Wrote 7 to address 84 - compare with the expected value 7`.
   - `tb_top` PASS on `memfile` (16 instructions) and `fib` (119 instructions, `$s0 = 0x000003DB = 987`).
   - Isolated Bug Experiment (Ex4 Q2: `wrmux` `d0`/`d1` swapped) executed on a temporary copy (`simulation/questa/logs/bug_exp4_wrmux_swapped.log`): `tb_top_manual` hits 41-line `Timeout` full of `x`, whereas `tb_top` pinpoints Cycle 0 `write register = 00000000, expected 00000002` immediately.
7. **Experiment 5 (CP5 — DE2-115 Wrapper & Quartus Synthesis/Timing):**
   - Completed `board/lab8_top.v` (`en` equation and 8-way `show` display mux). `tb_lab8_top` PASS (`0` errors).
   - `quartus/create_project.tcl` + Quartus Prime Lite `24.1std.0 Build 1077` full compile (`status=success`, `return_code=0`, `0` errors, `0` latches, `0` truncations): `5,602 / 114,480` LEs (5%), `3,187` registers (3%), `106 / 529` pins (20%), `0` memory bits / `0` M9K, **Slow 1200mV 85C `Fmax = 50.28 MHz`** (`+0.111 ns` setup slack; Slow 0C `54.64 MHz`), worst path `pcreg|q[6] -> regfile:rf|rf[11][4]` (`19.792 ns`).
   - JTAG check (`quartus_program(action="detect")`): `no_hardware` (`No JTAG hardware available`) $\rightarrow$ physical board tests honestly marked `NOT PERFORMED`.
8. **Experiment 6 (CP6 — `bne` & `ori` ISA Extension):**
   - Completed `exp6/{maindec,aludec,controller,immext}.v`.
   - `tb_controller_x` (11 rows), `test_ext` (22), `lab6_prog1` (11), `lab6_prog2` (9), `memfile` regression (16), and `tb_lab8_top_exp6` (`word 21 = 0x0000000F`, `word 22 = 0x000080F1`) all PASS; base `rtl/` CPU fails `lab6_prog1` at Cycle 7 (`PC = 0x1c`, `bne`) with `x` controls.
   - `quartus/exp6_board/create_project_exp6.tcl` + Quartus full compile (`status=success`, `PROG1 = test_ext.dat`): `5,462` LEs, `3,187` registers, `0` M9K, **Slow 1200mV 85C `Fmax = 50.89 MHz`** (`+0.350 ns` setup slack).
9. **Bonus Exercises (Bonus 1 `andi`/`slti` + Bonus 3 `jal`/`jr` + Quantitative Performance Analysis):**
   - Implemented in `lab8/bonus/` with `prog/bonus1_andi_slti.asm` (16 instructions PASS) and `prog/bonus3_jal_jr.asm` (101 instructions PASS, nested stack-frame subroutines) + full regression across all 8 starter programs PASS.
10. **Deliverables Generated:**
    - `report/DSD_Lab5_Report.docx` and `report/DSD_Lab5_Report.pdf`.
