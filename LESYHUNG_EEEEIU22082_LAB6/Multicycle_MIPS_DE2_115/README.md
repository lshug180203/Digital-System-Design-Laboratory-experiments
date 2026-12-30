# Multicycle MIPS Microprocessor on Terasic DE2-115 FPGA

Complete Digital System Design Laboratory implementation (Lab Exercises 0–12) of a 32-bit Multicycle MIPS Microprocessor with `bne` ISA extension, verified in **QuestaSim 2024.3** and **Icarus Verilog 12.0**, and compiled for the **Terasic DE2-115** (`Cyclone IV E EP4CE115F29C7`) in **Intel Quartus Prime Lite 24.1std.0**.

## Directory Structure
- `backup_original/` — Untouched archive of original `DSD_Lab_MultiCycle_code` and `DE2-115_board_files_v3`.
- `src/` — Complete Verilog RTL (`mux2/3/4`, `signext`, `sl2`, `flopr`, `flopenr`, `alu`, `aludec`, `regfile`, `mem`, `dp_fetch`, `dp_rtype`, `dp_mem`, `datapath`, `maindec` [13-state w/ `bne`], `controller`, `mips`, `top`).
- `tb/` — 24 testbenches + `ctrl_words.vh`, `alu.tv` (20 vectors), and `mips_monitor.v` (protocol assertions + 13-state/19-transition FSM coverage).
- `fpga/` — DE2-115 hardware wrapper (`top_de2_115.v`, `top_de2_115_lab.v`, `cpu_board.v`, `mips_dbg.v`, `datapath_dbg.v`, `regfile_dbg.v`, `mem_dbg.v`, `debounce.v`, `hex7seg.v`, `lab_demos.v`, `de2_115.qsf`, `de2_115.sdc`).
- `prog/` — `asm.py` (assembler + golden model with `bne`), assembly sources (`memfile.asm`, `rtype.asm`, `memtest.asm`, `fpga.asm`, `bne_test.asm`, `bne_fpga.asm`), and assembled golden files.
- `simulation/questa/` — `compile.do`, `run_all.do`, `wave.do`, `capture_waveforms.py`, `logs/` (26 transcripts + `master_run_all.log`), `waveforms/` (`.wlf`, `.do`, and 18 `*_explanation.md` files), `screenshots/` (18 genuine QuestaSim GUI PNGs).
- `simulation/iverilog/` — `run_iverilog_all.py`, `logs/` (26 transcripts), `vcd/`.
- `quartus/` — Lab 11/12 DE2-115 Quartus project (`multicycle_mips_de2_115.qpf/.qsf`, `de2_115.sdc`, `DE2_115_pin_assignments.csv`, `output_files/multicycle_mips_de2_115.sof` & full reports).
- `quartus_lab0/` — Dedicated Lab 0 DE2-115 Quartus project (`lab0_de2_115.qpf/.qsf`, `top_de2_115_lab`).
- `verification/` — Regression summary, FSM coverage report, lint audit (`vlog -lint -pedanticerrors` & `iverilog -Wall`), and 5-bug injection logs/report.
- `hardware_evidence/` — Honest hardware status record (physical JTAG test NOT PERFORMED due to no USB-Blaster attached).
- `documentation/` — `source_code_analysis.md`, `architecture.md`, `simulation_analysis.md`, `hardware_test_procedure.md`.
- `report/` — `Multicycle_MIPS_Laboratory_Report.docx` and `Multicycle_MIPS_Laboratory_Report.pdf`.

## How to Reproduce

### 1. Run Complete QuestaSim Regression (Labs 0–12, 26 Runs)
```powershell
cd simulation/questa
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -c -do "do run_all.do; quit -f"
```
To inspect any waveform interactively in QuestaSim GUI:
```powershell
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -gui -view waveforms/tb_top_manual.wlf -do waveforms/WF07b_processor_lw_j_sw.do
```

### 2. Run Complete Icarus Verilog Regression (26 Runs)
```powershell
python simulation/iverilog/run_iverilog_all.py
```

### 3. Re-Assemble Programs & Golden Model
```powershell
cd prog
python asm.py memfile.asm main
python asm.py bne_test.asm bne_test
python asm.py fpga.asm fpga
python asm.py bne_fpga.asm bne_fpga
```

### 4. Compile DE2-115 FPGA Project in Quartus Prime Lite 24.1
```powershell
cd quartus
& "C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe" --flow compile multicycle_mips_de2_115
```
Output bitstream: `quartus/output_files/multicycle_mips_de2_115.sof`.

### 5. Program Physical DE2-115 Board (When Hardware Is Connected)
Verify JTAG via `jtagconfig`, ensure DE2-115 `RUN/PROG` switch is on `RUN`, and program `quartus/output_files/multicycle_mips_de2_115.sof` via Quartus Prime Programmer (USB-Blaster), then follow `documentation/hardware_test_procedure.md`.
