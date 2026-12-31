# FSMs, Controller-Datapath Design and Memories on Terasic DE2-115 FPGA (Lab 3)

Complete Digital System Design Laboratory implementation (Lab Experiments 1–5 + Section III Bonus Switch Debouncer & 4-Digit Programmable Combination Lock) in **Verilog-2001** and **VHDL-2008**, verified in **QuestaSim 2024.3** (13/13 PASS, including pure VHDL and mixed Verilog/VHDL co-simulation) and **Icarus Verilog 12.0** (11/11 PASS), and compiled for the **Terasic DE2-115** (`Cyclone IV E EP4CE115F29C7`, `STUDENT_ID = 32'h00022082` / `INIT_CODE = 16'h2082` for `EEEEIU22082`) in **Intel Quartus Prime Lite 24.1std.0**.

## Directory Structure
- `backup_original/` — Untouched archive of all original Lab 3 starter files prior to modular restructuring.
- `src/` — Complete modular RTL (`hex7seg.v`, `tick_gen.v`, `key_pulse.v`, `seq1011_moore.v`, `seq1011_mealy.v`, `seq1011_moore_vhd.vhd`, `tl_timer.v`, `tl_fsm.v`, `msg_rom.v`, `scroller.v`, `ram16x8.v`, `recorder.v`, `sw_debounce.v`, `combo_lock.v`).
- `fpga/` — Terasic DE2-115 top-level wrappers (`lab3_ex1.v`, `lab3_ex2.v`, `lab3_ex2_vhd_top.v`, `lab3_ex3.v`, `lab3_ex4.v`, `lab3_ex5.v`, `lab3_bonus_lock.v`, `de2_115.qsf`, `de2_115.sdc`).
- `tb/` — 13 self-checking testbenches (unit, 256-bit random Moore/Mealy comparison, pure VHDL, mixed Verilog+VHDL, synchronous ROM/M9K RAM read-first checks, DE2-115 board wrappers, and bonus extension).
- `simulation/questa/` — `compile.do`, `run_all.do`, `wave.do`, `capture_waveforms.py`, `logs/` (13 transcripts + `master_run_all.log`), `waveforms/` (`.wlf`, `WF01..WF10.do`, `WF01..WF10_explanation.md`), `screenshots/` (10 genuine QuestaSim 2024.3 GUI PNGs).
- `simulation/iverilog/` — `run_iverilog_all.py`, `logs/` (11 transcripts), `vcd/`.
- `quartus/` — Unified DE2-115 Quartus project (`lab3_de2_115.qpf/.qsf/.sdc`, `DE2_115_pin_assignments.csv`, `bitstreams/lab3_ex1.sof..lab3_bonus_lock.sof`, `compile_summary_*.json`).
- `verification/` — Regression summary, FSM/memory functional coverage report, static lint audit (`vlog -lint -pedanticerrors`, `vcom -2008`, `iverilog -Wall`), and 5-bug fault-injection logs/report.
- `hardware_evidence/` — Honest hardware status record (physical JTAG test NOT PERFORMED due to no USB-Blaster attached).
- `documentation/` — `source_code_analysis.md`, `architecture.md`, `simulation_analysis.md`, `hardware_test_procedure.md`.
- `report/` — `FSM_Datapath_Memories_Laboratory_Report.docx` and `FSM_Datapath_Memories_Laboratory_Report.pdf`.

## How to Reproduce

### 1. Run Complete QuestaSim 2024.3 Regression (13 Runs, Verilog + VHDL + Mixed)
```powershell
cd simulation/questa
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -c -do "do run_all.do; quit -f"
```
To inspect any waveform interactively in QuestaSim GUI:
```powershell
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -gui -view waveforms/tb_lab3_ex5.wlf -do waveforms/WF09_ex5_recorder_play_loop.do
```

### 2. Run Complete Icarus Verilog Regression (11 Pure-Verilog Runs)
```powershell
python simulation/iverilog/run_iverilog_all.py
```

### 3. Compile DE2-115 FPGA Project in Quartus Prime Lite 24.1
```powershell
cd quartus
& "C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe" --flow compile lab3_de2_115
```
All 7 pre-compiled bitstreams are archived in `quartus/bitstreams/`.
