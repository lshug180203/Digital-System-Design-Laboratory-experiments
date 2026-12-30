# DSD Lab 4 — Basic Building Blocks of the Single-Cycle Microprocessor (DE2-115)

Complete, verified Verilog-2005 implementation of all ten experiments from **Digital System Design Laboratory – Lab 4** targeting the **Terasic DE2-115** FPGA kit (`Intel/Altera Cyclone IV E EP4CE115F29C7`).

---

## Directory Structure

```text
DSD_Lab4_Completed/
├── README.md                  # Build, simulation, and verification instructions
├── rtl/                       # Completed Verilog-2005 building blocks (Exp 1–10)
│   ├── flopr.v                # Exp 1: Parameterized register with async reset
│   ├── flopenr.v              # Exp 1: Parameterized register with async reset & clock enable
│   ├── adder.v                # Exp 2: 32-bit combinational adder
│   ├── pc_inc.v               # Exp 3: PC = PC + 4 datapath (flopenr + adder)
│   ├── imem.v                 # Exp 4: 64 x 32-bit instruction ROM ($readmemh)
│   ├── fetch.v                # Exp 5: Instruction fetch datapath (pc_inc + imem)
│   ├── mux2.v                 # Exp 6: Parameterized 2-to-1 multiplexer
│   ├── signext.v              # Exp 6: 16-to-32-bit sign extender
│   ├── sl2.v                  # Exp 6: Shift-left-by-2 (branch offset x4)
│   ├── regfile.v              # Exp 7: 32 x 32-bit register file (2R + 1W + debug rd3)
│   ├── alu.v                  # Exp 8: 32-bit MIPS ALU (AND, OR, ADD, SUB, SLT, zero)
│   ├── dmem.v                 # Exp 9: 64 x 32-bit data RAM (sync write, async read, rd2)
│   └── rtype_dp.v             # Exp 10: R-type datapath (regfile + alu + wdmux)
├── board/                     # DE2-115 board helpers, constraints, and all 10 top levels
│   ├── lab4_board.v           # hex7seg, tick_gen, key_pulse
│   ├── lab4_e1_top.v ... lab4_e10_top.v
│   └── lab4.sdc               # 50 MHz CLOCK_50 timing constraint
├── tb/                        # 12 official self-checking testbenches + alu.tv + tb_extra_boards.v
├── prog/                      # MIPS assembly test program (lab4_prog.asm/.dat/.lst)
├── sim/
│   ├── run_all.sh             # Icarus Verilog regression script (12 testbenches)
│   ├── questa/                # QuestaSim / ModelSim compilation, regression & wave scripts
│   │   ├── compile.do
│   │   ├── run_all.do
│   │   ├── wave_exp1.do ... wave_exp10.do
│   │   └── wave_exp6_mux2.do
│   └── out/
│       ├── logs/              # QuestaSim transcript logs (13 testbench logs + questa_run_all.log)
│       ├── native/            # QuestaSim native waveform datasets (.wlf)
│       └── waveforms/         # Real QuestaSim 2024.3 GUI waveform screenshots (.png)
├── quartus/                   # Quartus Prime Lite 24.1std project for EP4CE115F29C7
│   ├── lab4.qpf               # Quartus project file
│   ├── lab4.qsf               # Device, sources, SDC, and 106 official DE2-115 pin assignments
│   ├── lab4_prog.dat          # Program image for synthesis $readmemh
│   ├── compile_summary.json   # Compilation metrics across all 10 top-level entities
│   └── output_files_per_exp/  # Generated .sof bitstreams and compile logs for Exp 1–10
└── report/
    ├── Lab4_Technical_Report.docx
    ├── Lab4_Technical_Report.pdf
    ├── QuestaSim_Waveform_Verification_Report.docx
    └── QuestaSim_Waveform_Verification_Report.pdf
```

---

## Running Simulations

### 1. Icarus Verilog Regression Suite
From `DSD_Lab4_Completed/`:
```bash
sh sim/run_all.sh
```
On Windows with Git Bash installed:
```powershell
& "C:\Program Files\Git\bin\sh.exe" sim/run_all.sh
```
Expected result: all 12 testbenches (`tb_flopenr`, `tb_adder`, `tb_pc_inc`, `tb_imem`, `tb_fetch`, `tb_mux2`, `tb_signext`, `tb_regfile`, `tb_alu`, `tb_dmem`, `tb_rtype_dp`, `tb_boards`) report `0 errors -> PASS` with zero compiler warnings under `-g2005 -Wall`.

### 2. QuestaSim / ModelSim Batch Regression
From `DSD_Lab4_Completed/`:
```powershell
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -c -l "sim/out/logs/questa_run_all.log" -do "sim/questa/run_all.do"
```
This compiles all RTL, board modules, and testbenches (the 12 official testbenches plus supplementary `tb_extra_boards.v`) into `sim/out/work`, executes all 13 testbenches, saves native `.wlf` waveform datasets under `sim/out/native/`, and saves logs under `sim/out/logs/`.

*Note on `tb_pc_inc.v` in QuestaSim*: `sim/questa/compile.do` compiles all RTL/board modules and Verilog-2001 testbenches with `-vlog01compat`, and compiles `tb_pc_inc.v` with `-sv` so its `reg clk = 0` declaration initializer executes prior to `always @(negedge clk)` arming at `t = 0` (matching IEEE 1800 / Icarus Verilog `-g2005` semantics without modifying the provided testbench).

### 3. QuestaSim Interactive Waveforms
From `DSD_Lab4_Completed/` (after running `compile.do`):
```powershell
& "C:\altera_lite\24.1std\questa_fse\win64\vsim.exe" -gui -do "sim/questa/wave_exp10.do"
```
Replace `wave_exp10.do` with `wave_exp1.do` .. `wave_exp10.do` or `wave_exp6_mux2.do`.

---

## Quartus Prime FPGA Build & Hardware Programming

1. Open `quartus/lab4.qpf` in **Quartus Prime Lite 24.1std** (`EP4CE115F29C7`).
2. All 106 DE2-115 pins (`CLOCK_50`, `KEY[3:0]`, `SW[17:0]`, `LEDR[17:0]`, `LEDG[8:0]`, `HEX0..HEX7`) are assigned from the official `DE2_115_pin_assignments.csv`, and `board/lab4.sdc` constrains `CLOCK_50` at 50 MHz (20.0 ns).
3. To build Experiment `N`, set `lab4_eN_top` as the Top-Level Entity and run **Start Compilation**, or select the pre-built `quartus/output_files_per_exp/lab4_eN_top.sof` bitstream in Quartus Programmer when a Terasic DE2-115 board is connected via USB-Blaster.
