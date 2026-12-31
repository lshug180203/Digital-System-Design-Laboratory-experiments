# Arithmetic, Display and Sequential Building Blocks on Terasic DE2-115 FPGA (Lab 2)

Complete Digital System Design Laboratory implementation (Lab Experiments 1–6 + Section III Bonus Countdown Timer & PWM Dimmer) in **Verilog-2001** and **VHDL-2008**, verified in **QuestaSim 2024.3** (13/13 PASS, including pure VHDL and mixed Verilog/VHDL co-simulation) and **Icarus Verilog 12.0** (11/11 PASS), and compiled for the **Terasic DE2-115** (`Cyclone IV E EP4CE115F29C7`, `STUDENT_ID = 16'h2082` for `EEEEIU22082`) in **Intel Quartus Prime Lite 24.1std.0**.

## Directory Structure
- `backup_original/` — Untouched archive of all original Lab 2 starter files prior to modular restructuring.
- `src/` — Complete modular RTL (`hex7seg.v`, `alu4.v`, `d_latch.v`, `dff_async.v`, `dff_sync.v`, `reg_en.v`, `tick_gen.v`, `bcd_counter.v`, `knight_rider.v`, `lfsr8.v`, `bcd_counter_vhd.vhd`, `bcd_down_counter.v`, `pwm8.v`).
- `fpga/` — Terasic DE2-115 top-level wrappers (`lab2_ex1.v` .. `lab2_ex6.v`, `lab2_bonus_countdown.v`, `de2_115.qsf`, `de2_115.sdc`).
- `tb/` — 13 self-checking testbenches (unit, exhaustive 2,048-vector ALU, pure VHDL, mixed Verilog+VHDL, DE2-115 board wrappers, and bonus extension).
- `simulation/questa/` — `compile.do`, `run_all.do`, `wave.do`, `capture_waveforms.py`, `logs/` (13 transcripts + `master_run_all.log`), `waveforms/` (`.wlf`, `WF01..WF10.do`, `WF01..WF10_explanation.md`), `screenshots/` (10 genuine QuestaSim 2024.3 GUI PNGs).
- `simulation/iverilog/` — `run_iverilog_all.py`, `logs/` (11 transcripts), `vcd/`.
- `quartus/` — Unified DE2-115 Quartus project (`lab2_de2_115.qpf/.qsf/.sdc`, `DE2_115_pin_assignments.csv`, `bitstreams/lab2_ex1.sof..lab2_bonus_countdown.sof`, `compile_summary_*.json`).
- `verification/` — Regression summary, functional coverage report, static lint audit (`vlog -lint -pedanticerrors`, `vcom -2008`, `iverilog -Wall`), and 5-bug fault-injection logs/report.
- `hardware_evidence/` — Honest hardware status record (physical JTAG test NOT PERFORMED due to no USB-Blaster attached).
- `documentation/` — `source_code_analysis.md`, `architecture.md`, `simulation_analysis.md`, `hardware_test_procedure.md`.
- `report/` — `Sequential_Building_Blocks_Laboratory_Report.docx` and `Sequential_Building_Blocks_Laboratory_Report.pdf`.

## How to Reproduce

### 1. Run Complete QuestaSim 2024.3 Regression (13 Runs, Verilog + VHDL + Mixed)
```powershell
cd simulation/questa
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -c -do "do run_all.do; quit -f"
```
To inspect any waveform interactively in QuestaSim GUI:
```powershell
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -gui -view waveforms/tb_lab2_ex6.wlf -do waveforms/WF09_ex6_mixed_verilog_vhdl.do
```

### 2. Run Complete Icarus Verilog Regression (11 Pure-Verilog Runs)
```powershell
python simulation/iverilog/run_iverilog_all.py
```

### 3. Compile DE2-115 FPGA Project in Quartus Prime Lite 24.1
```powershell
cd quartus
& "C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe" --flow compile lab2_de2_115
```
All 7 pre-compiled bitstreams are archived in `quartus/bitstreams/`.
