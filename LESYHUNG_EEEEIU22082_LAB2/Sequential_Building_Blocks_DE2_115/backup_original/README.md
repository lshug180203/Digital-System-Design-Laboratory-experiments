# DSD Lab 2 — Arithmetic, Display and Sequential Building Blocks (DE2-115)

## Source boundary
This project is based only on the uploaded `DSD_Lab2_8_11_2026 (2).docx` manual. It is a new Lab 2 project and is unrelated to earlier MIPS/RISC-V projects.

## What the manual requires
The manual describes six experiments, all with DE2-115 board mappings / FPGA procedures. It also recommends pre-lab simulation with `tb_lab2.v` on Icarus Verilog or EDA Playground. Therefore this package provides **Quartus hardware RTL for all six experiments** and **EDA Playground simulation projects for all six experiments**. There are no core experiments in this manual classified as simulation-only; EDA is used for at-home pre-verification.

## Folder layout
- `Manual_Source/` — exact uploaded manual.
- `src/common/` — shared `hex7seg`, `tick_gen`, `bcd_counter` modules.
- `src/experiment1..6/` — one top-level source per experiment; Experiment 6 also has VHDL counter source.
- `Quartus/lab2/` — **one Quartus project for the entire lab**, as the manual specifies. Change the Top-Level Entity for each experiment; do not create six separate QPF projects.
- `EDA_Playground/Experiment1..6/` — stand-alone `design.v` + `testbench.v` code bundles to paste into EDA Playground. Exp 6 includes mixed-language and VHDL-only choices.
- `Simulation/` — local Icarus run helper and wave scripts.
- `Documentation/` — board pin CSV, source map and hardware test tables.
- `Report_Templates/` — report-ready test tables and photo placeholders.

## Board / Quartus setup
Target: Terasic DE2-115, Cyclone IV E `EP4CE115F29C7`, Quartus II 13.1, Verilog-2001. The board wrapper ports follow the manual: `CLOCK_50`, `KEY[3:0]`, `SW[17:0]`, `LEDR[17:0]`, `LEDG[8:0]`, `HEX0..HEX7`.

Open `Quartus/lab2/lab2.qpf`. Set the Top-Level Entity in `Assignments -> Settings -> General` before each compile:
- Experiment 1: `lab2_ex1`
- Experiment 2: `lab2_ex2`
- Experiment 3: `lab2_ex3`
- Experiment 4: `lab2_ex4`
- Experiment 5: `lab2_ex5`
- Experiment 6: `lab2_ex6`

The project contains all six top modules, common modules once, and the VHDL source once. This follows the manual's single-project workflow and avoids duplicate module definitions.

**Board-pin caution:** Pin locations are filled from Terasic DE2-115 pin tables. KEY/SW/HEX I/O standards depend on the physical board's JP6/JP7 jumper configuration; those standards are not guessed in the QSF. Confirm the jumpers and your board revision before final compilation/programming. LEDR/LEDG are assigned 2.5 V and CLOCK_50 3.3-V LVTTL. `Documentation/DE2_115_pin_assignments.csv` is included as the imported pin reference file.

For Experiment 3, KEY0 is intentionally used as a manual clock (as the manual requires); Quartus may warn that it is not a dedicated clock pin / has no TimeQuest constraint. This is expected only for this demonstration.

## Student ID
Replace the default `STUDENT_ID = 16'h1234` parameter in the top module instantiation / parameter setting with the last four hexadecimal digits of your student ID, as the manual instructs. Do not change the default if you want the sample display `1234` during simulation.

## EDA Playground
For Experiments 1–5: select Verilog/SystemVerilog, Icarus Verilog, paste the folder's `testbench.v` in the left pane and `design.v` in the right pane, enable EPWave, and click Run. Each bench prints PASS/FAIL and dumps a VCD.

Experiment 6 is mixed-language (Verilog top + VHDL counters). EDA Playground supports mixed Verilog/VHDL via `Use run.bash` with a mixed-language simulator; see the folder README and `run.bash.template`. If this option is unavailable on your EDA account, run the VHDL counter unit test with GHDL and perform full mixed-language integration in Quartus II 13.1.

## Status / honesty
- RTL sources, testbench sources, Quartus project setup, pin-location entries, and documentation: GENERATED.
- Static checks: performed by the package builder (module/end-module balance, expected modules, path existence, QSF target and top-level references, testbench source coverage).
- HDL simulation: NOT RUN in this build environment (Icarus/Questa/GHDL not installed here).
- Quartus compilation / .sof generation / physical DE2-115 test: NOT RUN here.
- Do not treat any expected results in the report tables as observed results; fill the Observed column and insert your own kit photographs after running the hardware.

## Manual references
- Board port table and common project flow: manual pp. 4–6.
- Experiment 1 decoder + test table: pp. 7–9.
- Experiment 2 ALU + flags: pp. 10–12.
- Experiment 3 storage elements: pp. 13–15.
- Experiment 4 stopwatch: pp. 16–19.
- Experiment 5 Knight Rider / LFSR: pp. 20–22.
- Experiment 6 mixed VHDL/Verilog: pp. 23–25.
- Additional exercises and report guidelines: pp. 26–27.
