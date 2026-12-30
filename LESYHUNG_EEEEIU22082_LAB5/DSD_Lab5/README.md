# DSD Lab 5 — Single-Cycle MIPS Microprocessor on DE2-115 FPGA

> **Naming Note:** The laboratory manual (`DSD Lab 5_ Single_Cycle_Microprocessor Design_updated_16_11_2026.docx`) is filed as **Lab 5** while internal running headers and starter HDL identifiers use **`lab8`** (`lab8/`, `lab8_top.v`, `lab8_board.v`, `lab8.sdc`). All original file and module names are preserved verbatim so testbenches, scripts, and Quartus assignments match the manual, while the report refers to the lab as **Lab 5** (confirm cover/submission naming convention with the TA).

---

## 1. Project Structure (`DSD_Lab5/`)

```text
DSD_Lab5/
├── original_backup/             # Pristine read-only backup of DSD_Lab5_student_files.zip (118 files)
├── lab8/                        # Active HDL, testbenches, assembly programs, and scripts
│   ├── rtl/                     # Base 10-instruction single-cycle MIPS & memories (Ex1–Ex5)
│   ├── exp6/                    # Extended ISA modules for bne & ori (Ex6)
│   ├── bonus/                   # Bonus 1 (andi, slti) & Bonus 3 (jal, jr) RTL + board/controller TBs
│   ├── board/                   # DE2-115 top wrapper (lab8_top.v), peripherals (lab8_board.v), SDC
│   ├── tb/                      # Unmodified starter unit, controller, CPU, and board testbenches + alu.tv
│   ├── prog/                    # mipsasm.py golden model + 8 starter & 2 bonus .asm/.dat/_trace.tv files
│   └── sim/                     # Starter run_all.sh script + out/ Icarus simulation workspace
├── simulation/questa/           # QuestaSim 2024.3 automation
│   ├── run_all.do               # Master compile + 31-target QuestaSim regression script (onfinish stop)
│   ├── wave_WF01.do..wave_WF09.do # 9 standalone waveform scripts (groups, radices, cursors, zoom)
│   ├── scripts/                 # Forwarding .do wrappers
│   ├── logs/                    # 31 per-test Questa transcripts, master log, WF01..09.wlf, bug logs
│   └── screenshots/             # GUI export guide (README_GUI_EXPORT.md) for real PNG screenshots
├── quartus/                     # Quartus Prime Lite 24.1 projects (EP4CE115F29C7, top lab8_top)
│   ├── create_project.tcl       # Experiment 5 Tcl project generator (memfile.dat + fib.dat)
│   ├── output_files/lab8.sof    # Experiment 5 FPGA bitstream (Slow 85C Fmax = 50.28 MHz)
│   ├── exp6_board/              # Experiment 6 FPGA build (create_project_exp6.tcl, PROG1=test_ext.dat)
│   │   └── output_files/lab8_exp6.sof # Experiment 6 FPGA bitstream (Slow 85C Fmax = 50.89 MHz)
│   └── quartus_build_results.json # Complete structured compilation, resource, timing & JTAG audit
├── hardware_evidence/           # JTAG detection record & DE2-115 step-by-step test guide
├── documentation/               # Engineering documentation
│   ├── source_code_analysis.md  # Pre-edit architecture, hierarchy, TODO & testbench audit
│   ├── prelab_and_checkpoints_summary.md # Pre-Lab Q1–Q6 solutions + CP1–CP6 summaries
│   └── regression_and_quartus_summary.md # 31-target regression & Quartus synthesis/timing tables
├── report/                      # Lab 5 Report deliverables
│   ├── DSD_Lab5_Report.docx     # Editable Microsoft Word report (complete Part IV structure)
│   ├── DSD_Lab5_Report.pdf      # Rendered PDF report
│   ├── figures/                 # High-resolution architectural active-path block diagrams
│   ├── generate_diagrams.py     # Reproducible diagram generator
│   ├── build_report.py          # Reproducible DOCX + PDF report builder
│   └── report_notes_running.md  # Stage-by-stage progressive report notes
└── README.md                    # This reproduction guide
```

---

## 2. Verified Workstation Environment

- **Host OS:** Windows 11 (`Windows-11-10.0.26300-SP0`)
- **Quartus Prime Lite:** `Version 24.1std.0 Build 1077 03/04/2025 SC Lite Edition` (`C:\altera_lite\24.1std\quartus\bin64`)
- **QuestaSim:** `Questa Intel Starter FPGA Edition-64 vsim/vlog 2024.3 (2024.09 Sep 10 2024)` (`C:\altera_lite\24.1std\questa_fse\win64`)
- **Python 3:** `Python 3.14.7` (`C:\Users\ADMIN\AppData\Local\Programs\Python\Python314\python.exe`)
- **Icarus Verilog:** `Icarus Verilog version 12.0 (devel)` (`C:\Users\ADMIN\iverilog12\bin\iverilog.exe`)
- **GTKWave:** `GTKWave Analyzer v3.3.100` (`C:\Users\ADMIN\iverilog12\gtkwave\bin\gtkwave.exe`)

---

## 3. How to Reproduce Everything

### 3.1 Re-Assemble Programs & Generate Golden Traces (`mipsasm.py`)
```powershell
cd c:\Users\ADMIN\Documents\DSD_lab\lab5\DSD_Lab5\lab8\prog
foreach ($f in Get-ChildItem *.asm) { python mipsasm.py $f.Name }
```
*(Always copy `.dat` and `*_trace.tv` from `lab8/prog/`—never from the legacy unpadded files in `lab8/sim/`.)*

### 3.2 Run Complete QuestaSim 2024.3 Regression (All 31 Targets)
```powershell
C:\altera_lite\24.1std\questa_fse\win64\vsim.exe -c -do "do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/run_all.do; quit -f"
```
All per-test logs and `questa_run_all_master.log` are written to `simulation/questa/logs/`.

### 3.3 View Waveforms & Export Real QuestaSim GUI Screenshots (`WF01` – `WF09`)
Launch `C:\altera_lite\24.1std\questa_fse\win64\vsim.exe` (GUI) and run in the Transcript pane:
```tcl
do C:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/simulation/questa/wave_WF07.do
```
*(Replace `WF07` with `WF01`..`WF09`; `onfinish stop` keeps the session open at `$finish`. Export screenshots via `File -> Export -> Image...` per `simulation/questa/screenshots/README_GUI_EXPORT.md`.)*

### 3.4 Build Quartus Prime Lite Projects (Experiment 5 & Experiment 6)
```powershell
# Experiment 5 (Base CPU: memfile.dat + fib.dat -> output_files/lab8.sof)
cd c:\Users\ADMIN\Documents\DSD_lab\lab5\DSD_Lab5\quartus
C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe -t create_project.tcl
C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe --flow compile lab8

# Experiment 6 (Extended CPU: memfile.dat + test_ext.dat -> output_files/lab8_exp6.sof)
cd c:\Users\ADMIN\Documents\DSD_lab\lab5\DSD_Lab5\quartus\exp6_board
C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe -t create_project_exp6.tcl
C:\altera_lite\24.1std\quartus\bin64\quartus_sh.exe --flow compile lab8_exp6
```

### 3.5 Regenerate Architectural Diagrams and Report (`DOCX` & `PDF`)
```powershell
python c:\Users\ADMIN\Documents\DSD_lab\lab5\DSD_Lab5\report\generate_diagrams.py
python c:\Users\ADMIN\Documents\DSD_lab\lab5\DSD_Lab5\report\build_report.py
```

---

## 4. Final Status Checklist

- [x] **Section 3:** Original backup verified (`118/118` SHA-256 matches; `DSD_Lab5_instructor_solutions.zip` untouched) & `documentation/source_code_analysis.md` complete.
- [x] **Section 4 (Pre-Lab + Ex1–Ex6 + 2 Bonuses):** All `19` `// TODO` lines implemented (`0` remaining); Pre-Lab Q1–Q6 solved; Ex1–Ex6 + Bonus 1 (`andi`/`slti`) & Bonus 3 (`jal`/`jr`) verified.
- [x] **Section 5 (QuestaSim & Waveforms):** `run_all.do` and `wave_WF01.do`–`wave_WF09.do` verified in QuestaSim `2024.3` (`WF01.wlf`–`WF09.wlf` generated; GUI export guide documented; no fake waveform screenshots invented).
- [x] **Section 6 (Regression):** `31/31` targets verified in both QuestaSim `2024.3` (`0` `vlog` warnings) and Icarus Verilog `12.0` (`-g2005 -Wall`, `0` warnings), including isolated bug experiments (`Ex1 Q1` & `Ex4 Q2`).
- [x] **Section 7 (Quartus & DE2-115):** Ex5 (`5,602` LEs, `3,187` FFs, `0` M9K, Slow 85C `Fmax = 50.28 MHz`) & Ex6 (`5,462` LEs, `3,187` FFs, `0` M9K, Slow 85C `Fmax = 50.89 MHz`, `PROG1 = test_ext.dat`) compiled with `0` errors, `0` latches, `0` truncations; JTAG `no_hardware` honestly recorded (`NOT PERFORMED`).
- [x] **Section 8 (Report):** `report/DSD_Lab5_Report.docx` and `report/DSD_Lab5_Report.pdf` generated and cross-checked.
