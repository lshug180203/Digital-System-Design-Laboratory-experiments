# Pipelined RISC-V Processor on FPGA (Terasic DE2-115) — DSD Lab 8

## Overview
Complete, verified implementation of the five-stage pipelined RV32I RISC-V processor (IF, ID, EX, MEM, WB) following the International University *DSD Lab 8 Manual* and Harris & Harris (*Digital Design and Computer Architecture: RISC-V Edition*, Section 7.5), targeted to the **Terasic DE2-115** (Cyclone IV E `EP4CE115F29C7`).

## Directory Structure
- `src/` — Original 19 RTL modules of the complete 5-stage pipelined RISC-V processor (preserved intact).
- `steps/` — Intermediate pipeline stages (Steps 1–8) for Lab Exercises 7–14.
- `ext/` — Optional Lab Exercise 18 extension (`bne` and `jalr`).
- `tb/` — Self-checking unit, step, system, board, demo, and DE2-115 testbenches (`tb_de2_115.v` added).
- `tests/`, `tests_ext/` — RV32I directed assembly tests (`riscvtest.s`, `t1_forward.s`, `t2_lwstall.s`, `t3_branch.s`, `t4_bne.s`, `t5_call.s`).
- `tools/` — Golden reference model (`rvgold.py`), partial-pipeline predictor (`step_expect.py`), constrained-random generator (`rand_test.py`), mutation tester (`mutate.py`), pure-Python RV32I assembler fallback (`rv32asm.py`), Windows regression runner (`run_all_win.py`), waveform/diagram/report generators.
- `fpga/de2_115/` — Dedicated Terasic DE2-115 Quartus Prime project (`top_de2_115.v`, `de2_115.qpf`, `de2_115.qsf`, `de2_115.sdc`, `DE2_115_pin_assignments.csv`, `README.md`, compiled `output_files/de2_115.sof`).
- `modelsim/` — Questa Intel Starter FPGA Edition 2024.3 / ModelSim scripts (`compile.do`, `simulate.do`, `wave.do`, `run_all.do`, and 12 dedicated waveform `.do` scripts).
- `results/` — Verified outputs from Icarus Verilog (`simulation/`), Questa (`modelsim/waveforms/`, `modelsim/transcripts/`), Quartus Prime Lite 24.1std (`quartus/`), and hardware test checklist (`hardware/`).
- `docs/` — Complete English academic DOCX report (`Pipelined_RISCV_DSD_Lab_Report.docx`), 13 technical architecture/timing diagrams (`diagrams/`), implementation notes, and verification summary.

## Quick Verification Commands
- **Icarus Verilog full regression (Linux / Git Bash):** `sh run_all.sh` (26 PASS, 0 FAIL + 200/200 random + 18 mutants)
- **Icarus Verilog full regression (Windows PowerShell):** `python tools/run_all_win.py` (26 PASS, 0 FAIL + 200/200 random + 18 mutants)
- **Questa 2024.3 full regression (includes `tb_de2_115`):** `vsim -c -do modelsim/run_all.do` (22/22 PASS, 0 Errors)
- **Quartus Prime Lite 24.1std full compile:** `cd fpga/de2_115 && quartus_sh --flow compile de2_115`
