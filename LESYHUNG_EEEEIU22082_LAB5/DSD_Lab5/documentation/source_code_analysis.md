# DSD Lab 5 (Starter Code `"Lab 8"`): Comprehensive Source Code Analysis

> **Stage:** Section 3 — Source Code Analysis (completed **before any RTL/testbench modification**)  
> **Primary Manual:** `DSD Lab 5_ Single_Cycle_Microprocessor Design_updated_16_11_2026.docx`  
> **Starter Archive:** `DSD_Lab5_student_files.zip` (**118 files** extracted verbatim to `original_backup/` — `DSD_Lab8_student/DSD_Lab8.docx` plus **117 files** under `lab8/` — verified 100% unmodified via SHA-256)  
> **Academic Integrity Note:** `DSD_Lab5_instructor_solutions.zip` has **not** been opened, extracted, listed, or searched.

---

## 1. Naming Convention Note & Project Layout

### 1.1 Lab 5 vs. Lab 8 Naming Discrepancy
- The updated manual file is titled **LAB 5: SINGLE-CYCLE MIPS MICROPROCESSOR DESIGN USING VERILOG ON THE DE2-115 FPGA KIT** on Page 1 and in Learning Outcomes (Page 2), whereas running headers (`Digital System Design - Lab 8`), internal figure captions, and all starter code identifiers (`lab8/`, `lab8_top.v`, `lab8_board.v`, `lab8.sdc`, `tb_lab8_top.v`, `DSD_Lab8_student/`) retain the name **Lab 8** (from the unified replacement of legacy 2025 Labs 4–6).
- **Policy Followed:** All directory names, file names, and Verilog module/instance identifiers (`lab8/`, `lab8_top`, etc.) are preserved verbatim so testbenches, scripts, and Quartus assignments match the manual. The written report will refer to the assignment as **Lab 5**.
- **Action Reminder for Student:** Confirm with the TA whether the cover sheet / submission archive should be labeled **Lab 5** while keeping `lab8_top` inside the Verilog/Quartus project.

### 1.2 Workspace Directory Structure (`DSD_Lab5/`)
```text
c:/Users/ADMIN/Documents/DSD_lab/lab5/DSD_Lab5/
├── original_backup/          # Pristine extraction of DSD_Lab5_student_files.zip (read-only backup)
├── lab8/                     # Working HDL, testbenches, programs, and scripts (currently 100% unmodified)
│   ├── rtl/                  # Base single-cycle MIPS processor & memories (17 Verilog files)
│   ├── exp6/                 # Experiment 6 extended modules for bne & ori (6 Verilog files)
│   ├── board/                # DE2-115 wrapper, helper peripherals, TimeQuest SDC (3 files)
│   ├── tb/                   # Unit, controller, datapath, CPU, and board testbenches + alu.tv (16 files)
│   ├── prog/                 # mipsasm.py golden model + 8 *.asm programs & 64-word padded outputs (33 files)
│   ├── sim/                  # run_all.sh regression script + legacy unpadded outputs (25 files)
│   └── README.txt            # Original 8-line starter instructions
├── simulation/questa/        # QuestaSim scripts/, logs/, and GUI waveform screenshots/
├── quartus/                  # Quartus Prime project directory (for Experiment 5 & Experiment 6)
├── hardware_evidence/        # DE2-115 board photos / hardware verification records
├── documentation/            # Engineering analysis and checkpoint notes (this document)
├── report/                   # Editable DOCX and PDF lab report deliverables
└── README.md                 # Project reproduction guide
```

---

## 2. Verified Hardware & Software Environment

All tool versions below were directly probed on this workstation (no unverified claims):

| Component | Probed Version / Details | Path / Verification Method |
|---|---|---|
| **Host OS** | Windows 11 (`Windows-11-10.0.26300-SP0`) | `quartus_detect` MCP tool |
| **Target Board & Device** | Terasic DE2-115, Cyclone IV E `EP4CE115F29C7` (`CLOCK_50` = 50 MHz, USB-Blaster) | Note: Quartus uses `EP4CE115F29C7` (without lead-free `N` ordering suffix); `cycloneive` device database verified in `quartus/common/devinfo/cycloneive` |
| **Quartus Prime Lite** | `Version 24.1std.0 Build 1077 03/04/2025 SC Lite Edition` | `C:\altera_lite\24.1std\quartus\bin64` (verified via `quartus_detect`) |
| **QuestaSim** | `Questa Intel Starter FPGA Edition-64 vsim / vlog 2024.3 Simulator/Compiler 2024.09 Sep 10 2024` | `C:\altera_lite\24.1std\questa_fse\win64` (`SALT_LICENSE_SERVER=C:/Users/ADMIN/LR-223164_License.dat` verified working in `vsim -c`); legacy `C:\modeltech_6.5` present on disk and deprioritized |
| **Python 3** | `Python 3.14.7` | `C:\Users\ADMIN\AppData\Local\Programs\Python\Python314\python.exe` (verified running `mipsasm.py` with 0 line-content differences across all 32 generated files for all 8 `.asm` programs; note Windows default text mode emits CRLF vs. Unix LF in the starter archive) |
| **Icarus Verilog** | `Icarus Verilog version 12.0 (devel) (s20150603-1539-g2693dd32b)` | `C:\Users\ADMIN\iverilog12\bin\iverilog.exe` (also shimmed at `C:\Users\ADMIN\scoop\shims\iverilog.cmd`; note `.cmd` shim strips unescaped quotes in `-P tb_top.PROG="..."`, so invoke `iverilog.exe` directly on Windows) |
| **GTKWave** | `GTKWave Analyzer v3.3.100 (w)1999-2019 BSI` | `C:\Users\ADMIN\iverilog12\gtkwave\bin\gtkwave.exe` (installed locally inside `iverilog12`, not on global `PATH`) |
| **DE2-115 Pin CSV** | Quartus II 9.1 Terasic DE2-115 pin table (106/106 `lab8_top` scalar pins matched) | **Missing from `DSD_Lab5_student_files.zip`** (as expected per Section 7); available in workspace root at `c:\Users\ADMIN\Documents\DSD_lab\DE2_115_pin_assignments.csv` and verified against all 106 scalar ports of `lab8_top` |

---

## 3. Complete Design Hierarchy & File Inventory

### 3.1 Module Instantiation Hierarchies

#### A. Simulation Processor Top (`rtl/top.v` — Experiments 3 & 4)
```text
top #(FILE="memfile.dat")                     [rtl/top.v] (en tied to 1'b1, dbg_ra=5'd0, a2=6'd0)
├── mips (instance: mips)                     [rtl/mips.v]
│   ├── controller (instance: c)              [rtl/controller.v]  <-- HAS TODO (pcsrc)
│   │   ├── maindec (instance: md)            [rtl/maindec.v]     <-- HAS TODO (lw, sw, beq, addi, j)
│   │   └── aludec  (instance: ad)            [rtl/aludec.v]      <-- HAS TODO (sub, and, or, slt)
│   └── datapath (instance: dp)               [rtl/datapath.v]    <-- HAS TODO (Steps B, C, D)
│       ├── flopenr #(32) (instance: pcreg)   [rtl/flopenr.v]     (Step A - already instantiated)
│       ├── adder         (instance: pcadd1)  [rtl/adder.v]       (Step A - already instantiated)
│       ├── regfile       (instance: rf)      [rtl/regfile.v]     <-- HAS TODO (Step B + regfile body)
│       ├── mux2 #(5)     (instance: wrmux)   [rtl/mux2.v]        (Step B TODO in datapath)
│       ├── signext       (instance: se)      [rtl/signext.v]     (Step B TODO in datapath)
│       ├── mux2 #(32)    (instance: srcbmux) [rtl/mux2.v]        (Step B TODO in datapath)
│       ├── alu           (instance: alu)     [rtl/alu.v]         <-- HAS TODO (Step B + alu body)
│       ├── mux2 #(32)    (instance: resmux)  [rtl/mux2.v]        (Step C TODO in datapath)
│       ├── sl2           (instance: immsh)   [rtl/sl2.v]         (Step D TODO in datapath)
│       ├── adder         (instance: pcadd2)  [rtl/adder.v]       (Step D TODO in datapath)
│       ├── mux2 #(32)    (instance: pcbrmux) [rtl/mux2.v]        (Step D TODO in datapath)
│       └── mux2 #(32)    (instance: pcmux)   [rtl/mux2.v]        (Step D TODO in datapath)
├── imem #(.FILE(FILE)) (instance: imem)      [rtl/imem.v]
└── dmem                (instance: dmem)      [rtl/dmem.v]
```

#### B. Standalone Instruction Fetch Unit (`rtl/fetch.v` — Experiment 3 Step A)
```text
fetch #(FILE="memfile.dat")                   [rtl/fetch.v] (Complete; excluded from Quartus project)
├── flopenr #(32) (instance: pcreg)           [rtl/flopenr.v] (en tied to 1'b1)
├── adder         (instance: pcadd1)          [rtl/adder.v]
└── imem #(.FILE(FILE)) (instance: imem)      [rtl/imem.v]
```
*(Note: `rtl/flopr.v` is also included in `rtl/` solely for side-by-side comparison against `flopenr` in `tb_flopenr.v`; `top.v`, `fetch.v`, and `flopr.v` are excluded from the Quartus project.)*

#### C. DE2-115 FPGA Top-Level (`board/lab8_top.v` — Experiment 5)
```text
lab8_top #(PROG0="memfile.dat", PROG1="fib.dat", N_SLOW=25_000_000, N_FAST=1_000_000) [board/lab8_top.v] <-- HAS 2 TODOs
├── Reset synchronizer (rsync[1:0] on CLOCK_50 & active-low KEY[1])
├── key_pulse           (instance: kp0)       [board/lab8_board.v] (KEY[0] -> single-clock step pulse)
├── tick_gen #(N_SLOW)  (instance: ts)        [board/lab8_board.v] (2 Hz enable pulse at 50 MHz)
├── tick_gen #(N_FAST)  (instance: tf)        [board/lab8_board.v] (50 Hz enable pulse at 50 MHz)
├── mips                (instance: cpu)       [rtl/mips.v or exp6/mips.v]
├── imem #(PROG0)       (instance: im0)       [rtl/imem.v]         (selected when prog == 0)
├── imem #(PROG1)       (instance: im1)       [rtl/imem.v]         (selected when prog == 1)
├── dmem                (instance: dm)        [rtl/dmem.v]         (.we(memwrite & en), .a2(SW[10:5]))
├── Execution monitor (count[31:0], pass latch on mem[84]==7, blink toggle, halted self-jump wire)
└── Display mux (case SW[15:13] -> show[31:0]) + 8x hex7seg (h0..h7 -> HEX0..HEX7) [board/lab8_board.v]
```

#### D. Experiment 6 Extended Processor (`exp6/` — `bne` and `ori`)
Replaces `rtl/{maindec, aludec, controller, signext, datapath, mips}.v` with:
- `exp6/mips.v` (**Complete** in starter pack — already wires `zeroext` between `controller` and `datapath`)
- `exp6/datapath.v` (**Complete** in starter pack — already instantiates all Steps A–D blocks with `immext se`)
- `exp6/maindec.v` (**Incomplete** — `// TODO` for `bne` and `ori` rows in 11-bit `controls`)
- `exp6/aludec.v` (**Incomplete** — `// TODO` for `aluop == 2'b11` -> OR)
- `exp6/controller.v` (**Incomplete** — `// TODO` for `pcsrc` combining `beq` and `bne`)
- `exp6/immext.v` (**Incomplete** — `// TODO` for selectable sign/zero extension)

### 3.2 Complete Source File Status Table

| Folder | File | Module(s) | Lines | Starter Status | Used In |
|---|---|---|---:|---|---|
| `rtl/` | `mux2.v` | `mux2 #(WIDTH=32)` | 9 | Complete | Ex1–Ex6, Quartus |
| `rtl/` | `adder.v` | `adder` | 6 | Complete | Ex1–Ex6, Quartus |
| `rtl/` | `sl2.v` | `sl2` | 6 | Complete | Ex1–Ex6, Quartus |
| `rtl/` | `signext.v` | `signext` | 6 | Complete | Ex1–Ex5, Quartus (base) |
| `rtl/` | `flopr.v` | `flopr #(WIDTH=32)` | 11 | Complete | Ex1 (`tb_flopenr` only) |
| `rtl/` | `flopenr.v` | `flopenr #(WIDTH=32)` | 13 | Complete | Ex1–Ex6, Quartus |
| `rtl/` | `regfile.v` | `regfile` | 17 | **TODO (lines 15–16)** | Ex1–Ex6, Quartus |
| `rtl/` | `alu.v` | `alu` | 17 | **TODO (lines 14–16)** | Ex1–Ex6, Quartus |
| `rtl/` | `aludec.v` | `aludec` | 18 | **TODO (line 14)** | Ex1–Ex5, Quartus (base) |
| `rtl/` | `maindec.v` | `maindec` | 17 | **TODO (line 14)** | Ex1–Ex5, Quartus (base) |
| `rtl/` | `controller.v` | `controller` | 18 | **TODO (line 17)** | Ex2–Ex5, Quartus (base) |
| `rtl/` | `datapath.v` | `datapath` | 30 | **TODO (lines 27–29)** | Ex3–Ex5, Quartus (base) |
| `rtl/` | `mips.v` | `mips` | 28 | Complete | Ex3–Ex5, Quartus (base) |
| `rtl/` | `imem.v` | `imem #(FILE)` | 11 | Complete | Ex1, Ex3–Ex6, Quartus |
| `rtl/` | `dmem.v` | `dmem` | 16 | Complete | Ex1, Ex3–Ex6, Quartus |
| `rtl/` | `top.v` | `top #(FILE)` | 17 | Complete | Ex3, Ex4, Ex6 (sim only) |
| `rtl/` | `fetch.v` | `fetch #(FILE)` | 11 | Complete | Ex3 Step A (sim only) |
| `exp6/` | `maindec.v` | `maindec` (11-bit) | 26 | **TODO (lines 20, 22)** | Ex6, Quartus (Ex6) |
| `exp6/` | `aludec.v` | `aludec` (`aluop=11`) | 20 | **TODO (line 10)** | Ex6, Quartus (Ex6) |
| `exp6/` | `controller.v` | `controller` (+`zeroext`) | 18 | **TODO (line 17)** | Ex6, Quartus (Ex6) |
| `exp6/` | `immext.v` | `immext` | 9 | **TODO (line 8)** | Ex6, Quartus (Ex6) |
| `exp6/` | `datapath.v` | `datapath` (+`zeroext`) | 47 | Complete | Ex6, Quartus (Ex6) |
| `exp6/` | `mips.v` | `mips` (+`zeroext`) | 29 | Complete | Ex6, Quartus (Ex6) |
| `board/` | `lab8_board.v` | `hex7seg`, `tick_gen`, `key_pulse` | 42 | Complete | Ex5, Ex6, Quartus |
| `board/` | `lab8_top.v` | `lab8_top` | 93 | **TODO (lines 46, 80–81; syntax error until filled)** | Ex5, Ex6, Quartus |
| `board/` | `lab8.sdc` | SDC constraints | 3 | Complete (`CLOCK_50` 20.000 ns) | Ex5, Ex6, Quartus |

---

## 4. Datapath Architecture Analysis

The datapath (`rtl/datapath.v`) implements the 32-bit Harris & Harris single-cycle MIPS microarchitecture enhanced with a synchronous **clock-enable (`en`)** and a **non-intrusive debug register read port (`dbg_ra`/`dbg_rd`)**:

1. **Step A — Instruction Fetch (`pcreg`, `pcadd1`):**
   - `flopenr #(32) pcreg` updates `pc` to `pcnext` on `posedge clk` only when `en == 1'b1` (asynchronously clearing `pc <= 0` on `posedge reset`). When `en == 1'b0`, `pc` holds its value without gating `clk`.
   - `adder pcadd1` computes `pcplus4 = pc + 32'd4`.
   - Instruction memory `imem` resides outside `mips` (in `top.v` or `lab8_top.v`) and outputs `instr = RAM[pc[7:2]]` combinationally.

2. **Step B — Register File, Immediate Extension & ALU (`rf`, `wrmux`, `se`, `srcbmux`, `alu`):**
   - `regfile rf`:
     - Read port 1: `ra1 = instr[25:21]` (`rs`) $\rightarrow$ `rd1 = srca` (combinational; hardwired `0` when `ra1 == 5'd0`).
     - Read port 2: `ra2 = instr[20:16]` (`rt`) $\rightarrow$ `rd2 = writedata` (combinational; also supplies store data for `sw`).
     - Debug port 3: `ra3 = dbg_ra` $\rightarrow$ `rd3 = dbg_rd` (combinational; wired to `SW[4:0]` on DE2-115, `5'd0` in `top.v`).
     - Write port 3: `wa3 = writereg`, `wd3 = result`, synchronous on `posedge clk` enabled by `we3 = regwrite & en` (gating with `en` prevents premature/repeated register writes while paused in board step/slow-run modes).
   - `mux2 #(5) wrmux`: selects destination register `writereg = regdst ? instr[15:11] (rd) : instr[20:16] (rt)`.
   - `signext se` (base) / `immext se` (Exp 6): extends `instr[15:0]` to 32-bit `signimm`. In `exp6/immext.v`, `zeroext == 1` zero-extends `{16'b0, a}` for logical immediates (`ori`), while `zeroext == 0` sign-extends `{{16{a[15]}}, a}`.
   - `mux2 #(32) srcbmux`: selects second ALU operand `srcb = alusrc ? signimm : writedata`.
   - `alu alu`:
     - Uses a single 32-bit adder/subtractor: `bb = alucontrol[2] ? ~b : b` and `sum = a + bb + alucontrol[2]`. When `alucontrol[2] == 1` (`sub` = `110`, `slt` = `111`), `sum = a + ~b + 1 = a - b`.
     - Signed subtraction overflow detection: `ovf = (a[31] ^ b[31]) & (a[31] ^ sum[31])` (overflow occurs when `a` and `b` have opposite signs and `sum` has the opposite sign from `a`).
     - `slt` (`alucontrol == 3'b111`): outputs `{31'b0, sum[31] ^ ovf}` (`N ^ V`), fixing the Lecture 9 `sum[31]` bug for extreme signed comparisons where `a - b` overflows 32-bit signed two's complement.
       - **Manual vs. `tb/alu.tv` Vector Audit:** `tb/alu.tv` tests signed-overflow `slt` at **0-indexed Vector #14** (`alu.tv` line 15: `7_80000000_7FFFFFFF_00000001_0`, $-2^{31} < 2^{31}-1 \rightarrow 1, z=0$) and **Vector #15** (`alu.tv` line 16: `7_7FFFFFFF_80000000_00000000_1`, $2^{31}-1 < -2^{31} \rightarrow 0, z=1$). Note that the `0x80000000 < 0x00000001` case discussed in Manual Page 10 / CP1 is a pedagogical example rather than one of the 16 lines in `tb/alu.tv` (and Manual Page 10's illustrative comment line `7_80000000_00000001_00000001_1` contains a typographic trailing `_1` for `zero`, whereas `result == 1` yields `zero == 0`).
     - `zero`: `assign zero = (result == 32'b0);` (evaluated from `result`, not `sum`).

3. **Step C — Data Memory Result Multiplexer (`resmux`):**
   - Data memory `dmem` is external to `mips`, addressed by `aluout` (`dataadr`) with write data `writedata` and read output `readdata`.
   - `mux2 #(32) resmux`: selects register writeback data `result = memtoreg ? readdata : aluout`.

4. **Step D — Next-PC Branch & Jump Logic (`immsh`, `pcadd2`, `pcbrmux`, `pcmux`):**
   - `sl2 immsh`: shifts `signimm` left by 2 (`signimmsh = {signimm[29:0], 2'b00}`), converting word offset to byte offset.
   - `adder pcadd2`: computes branch target `pcbranch = pcplus4 + signimmsh`.
   - `mux2 #(32) pcbrmux`: selects `pcnextbr = pcsrc ? pcbranch : pcplus4`.
   - `mux2 #(32) pcmux`: selects `pcnext = jump ? {pcplus4[31:28], instr[25:0], 2'b00} : pcnextbr`.

---

## 5. Control Unit Architecture Analysis

The controller (`rtl/controller.v` and `exp6/controller.v`) is purely combinational and partitioned into two decoders plus branch gating:

### 5.1 Base Controller (`rtl/maindec.v`, `rtl/aludec.v`, `rtl/controller.v`)
- **`maindec`** maps `op = instr[31:26]` to the 9-bit packed vector:
  `controls = {regwrite, regdst, alusrc, branch, memwrite, memtoreg, jump, aluop[1:0]}`
  - Supported opcodes: R-type (`000000`), `lw` (`100011`), `sw` (`101011`), `beq` (`000100`), `addi` (`001000`), `j` (`000010`).
  - Don't-care (`X`) entries in Table 8 are assigned `0` in RTL, while `tb_maindec` and `tb_controller` mask `x` positions during comparison so any valid `0`/`1` choice passes.
  - Unknown opcodes hit `default: controls = 9'bxxxxxxxxx;`, deliberately propagating `x` in simulation so unsupported instructions fail visibly rather than silently executing a NOP.
- **`aludec`** maps `aluop[1:0]` and `funct = instr[5:0]` to `alucontrol[2:0]`:
  - `aluop == 2'b00` $\rightarrow$ `3'b010` (`add` for `lw`, `sw`, `addi`)
  - `aluop == 2'b01` $\rightarrow$ `3'b110` (`sub` for `beq`)
  - `aluop == 2'b1x` (R-type) $\rightarrow$ decodes `funct`: `100000` (`add` $\rightarrow$ `010`), `100010` (`sub` $\rightarrow$ `110`), `100100` (`and` $\rightarrow$ `000`), `100101` (`or` $\rightarrow$ `001`), `101010` (`slt` $\rightarrow$ `111`), `default` $\rightarrow$ `3'bxxx`.
- **Branch gate (`controller.v`)**: `pcsrc = branch & zero`.
- **Board LED Debug Vector (`mips.v`)**:
  - `dbg_ctrl[8:0] = {pcsrc, zero, jump, branch, memtoreg, memwrite, alusrc, regdst, regwrite}` $\rightarrow$ `LEDR[8:0]`.
  - `dbg_alucontrol[2:0] = alucontrol` $\rightarrow$ `LEDR[11:9]`.

### 5.2 Experiment 6 Extended Controller (`exp6/maindec.v`, `exp6/aludec.v`, `exp6/controller.v`)
- **`exp6/maindec`** widens `controls` to 11 bits:
  `{regwrite, regdst, alusrc, branch, bne, memwrite, memtoreg, jump, zeroext, aluop[1:0]}`
  - Adds `bne` (`op = 6'b000101`: `bne = 1`, `aluop = 2'b01` for subtraction) and `ori` (`op = 6'b001101`: `regwrite = 1`, `alusrc = 1`, `zeroext = 1`, `aluop = 2'b11`).
- **`exp6/aludec`** adds `2'b11: alucontrol = 3'b001;` (bitwise OR for `ori`).
- **`exp6/controller`** computes `pcsrc = (branch & zero) | (bne & ~zero)` and exports `zeroext` to `exp6/datapath`.

---

## 6. Memories, Board Wrapper & Golden Model Analysis

### 6.1 Instruction & Data Memories (`rtl/imem.v`, `rtl/dmem.v`)
- **`imem` (64 $\times$ 32-bit combinational ROM, 2,048 bits):**
  - Addressed by word index `a = pc[7:2]` (byte addresses `0x00`..`0xFC`; bits `[1:0]` are ignored, upper bits `[31:8]` unused).
  - Initialized via `initial $readmemh(FILE, RAM);` with **no** preceding zero-clearing loop (preventing Quartus synthesis from prioritizing a zero loop over `$readmemh`).
- **`dmem` (64 $\times$ 32-bit synchronous-write, dual asynchronous-read RAM, 2,048 bits):**
  - Initialized to all zeros (`RAM[i] = 32'b0`) in `initial`.
  - Processor port: combinational read `rd = RAM[a[7:2]]`, synchronous write on `posedge clk` when `we` is high (`RAM[a[7:2]] <= wd`). Because the 64-word array is indexed strictly by `a[7:2]` with no alignment-exception hardware, low byte-offset bits `a[1:0]` (and upper bits `a[31:8]`) do not participate in word selection.
  - Board debug port: combinational read `rd2 = RAM[a2]` driven by `SW[10:5]` in `lab8_top`.
  - **FPGA Resource Implication:** Because both `regfile` (32 $\times$ 32 = 1,024 bits, or 31 $\times$ 32 = 992 non-zero register bits) and `dmem` (64 $\times$ 32 = 2,048 bits) have **asynchronous (unclocked) read ports**, Cyclone IV E M9K embedded SRAM blocks (which require registered synchronous reads/inputs) cannot implement them directly; Quartus synthesizes them into ~3,000 D flip-flops and multiplexer LEs.

### 6.2 Critical Finding: `lab8/prog/*.dat` vs. `lab8/sim/*.dat` File Padding Discrepancy
Inspection of `DSD_Lab5_student_files.zip` revealed duplicate `.dat`, `.lst`, `_trace.tv`, and `_final.txt` files in `lab8/sim/` vs. `lab8/prog/`:
- **`lab8/prog/*.dat` (576 bytes, 64 lines)** and **`lab8/prog/*_trace.tv` (26,624 bytes, 512 lines)** are properly padded by `mipsasm.py` (`00000000` NOPs up to 64 words for `imem`, and `xxxxxxxx...` sentinel lines up to 512 entries for `tb_top`).
- **`lab8/sim/*.dat` (81–162 bytes, 9–18 lines)** and **`lab8/sim/*_trace.tv` (468–6,188 bytes)** are **unpadded legacy files**! If used directly with `$readmemh`, words above the program length in `imem` remain uninitialized (`32'hxxxxxxxx` instead of `00000000` NOPs), breaking board run-through after `0x44` in `memfile.asm` and triggering `$readmemh` range warnings in QuestaSim/Quartus.
- **Rule:** Always copy `.dat` and `_trace.tv` files from **`lab8/prog/`** (just as `sim/run_all.sh` line 6 does: `cp $T/alu.tv $P/*.dat $P/*_trace.tv sim/out/`), never from `lab8/sim/`.

### 6.3 Board Wrapper & Timing (`board/lab8_top.v`, `board/lab8_board.v`, `board/lab8.sdc`)
- **Single Clock Domain (`CLOCK_50`, 50 MHz / 20.000 ns in `lab8.sdc`):** No divided or push-button clocks are used anywhere.
- **Reset (`KEY[1]`, active-low):** 2-FF synchronizer `rsync` asserts `reset = 1` asynchronously on `!KEY[1]` and releases `reset = 0` synchronously after two `CLOCK_50` rising edges. `reset` clears `pc`, `count`, `pass`, and `blink`, and latches `prog <= SW[12]` (while `regfile` and `dmem` retain contents unless overwritten).
- **Clock Enable (`en`):** Generated from `step` (`key_pulse` 3-FF synchronizer + falling-edge pulse on `KEY[0]`), `tick_slow` (2 Hz, `N_SLOW = 25,000,000`), or `tick_fast` (50 Hz, `N_FAST = 1,000,000`), gated off whenever `reset` is active:
  `en = ~reset & (SW[17] ? (SW[16] ? tick_fast : tick_slow) : step)`
- **PASS & Halt Indicators:**
  - `LEDG[0]` (`pass`): latches `1'b1` when `en && memwrite && dataadr == 32'd84 && writedata == 32'd7`.
  - `LEDG[7]` (`halted`): combinational self-jump detector `(instr[31:26] == 6'b000010) && ({pc[31:28], instr[25:0], 2'b00} == pc)`.

### 6.4 Python Assembler & Golden ISS (`prog/mipsasm.py`)
- Assembles `.asm` source into 64-word `.dat` hex images and `.lst` listings, then simulates up to `max_cycles = 200` (halting early when `npc == pc`, i.e., `end: j end`, or when `pc` leaves assembled instructions).
- Already supports base 10 instructions (`add`, `sub`, `and`, `or`, `slt`, `addi`, `lw`, `sw`, `beq`, `j`), Experiment 6 (`bne`, `ori`), and bonus instructions (`andi`, `slti`, `jal`, `jr`, `nop`).
- Emits 44-hex-digit (176-bit) lines in `*_trace.tv`:
  `pc[31:0]_instr[31:0]_we[3:0]_wreg[7:0]_wval[31:0]_mw[3:0]_maddr[31:0]_mdata[31:0]`
  (Note: writes targeting `$0` suppress `we` to `0` in `mipsasm.py` **line 83** (`if we and wreg == 0: we = 0`), matching `tb_top.v` line 58: `else if (dut.mips.dp.regwrite !== 1'b0 && dut.mips.dp.writereg !== 5'd0)`. Also note `mipsasm.py` lines 94–103 use default text-mode `open(..., "w")` without `newline="\n"`, producing CRLF line endings on Windows vs. LF in the starter zip, which `$readmemh` accepts identically in both QuestaSim and Icarus Verilog.)

---

## 7. Complete Inventory of Every `// TODO` in the Starter Pack

An exhaustive search across all 117 files in `lab8/` found **19 `// TODO` comment lines across 11 Verilog source files** (plus 1 instructional mention in `README.txt:3`):

| # | Stage | File & Line(s) | Module | Exact Starter `// TODO` Comment | Current Unmodified Behavior | Required Implementation (per Manual) |
|---:|---|---|---|---|---|---|
| 1 | **Ex1** | `rtl/regfile.v:15-16` | `regfile` | `// TODO: write rf[wa3] on the rising edge when we3; three combinational reads,` / `// TODO: register 0 always reads 0` | `rd1`, `rd2`, `rd3` undriven (`32'hzzzzzzzz`); `tb_regfile` fails with 33 errors | Clocked write `if (we3) rf[wa3] <= wd3;` on `posedge clk`; combinational `rd1`, `rd2`, `rd3` returning `32'b0` when address is `0` |
| 2 | **Ex1** | `rtl/alu.v:14-16` | `alu` | `// TODO: invert b for sub/slt (alucontrol[2]), add with carry-in alucontrol[2],` / `// TODO: compute overflow, select and/or/sum/slt with a case on alucontrol[1:0],` / `// TODO: and set zero when result == 0 (see the header comment and Lecture 9)` | `result = 32'hxxxxxxxx`, `zero = 1'bz`; `tb_alu` fails all 16 vectors | `bb`, `sum`, signed `ovf`, `case (alucontrol[1:0])` with `{31'b0, sum[31] ^ ovf}` for `slt`, and `assign zero = (result == 32'b0);` |
| 3 | **Ex1 / Ex2** | `rtl/aludec.v:14` | `aludec` | `// TODO: add the funct rows for sub, and, or, slt (Table 9)` | Only `add` (`100000`), `aluop=00`, `aluop=01` implemented; `tb_aludec` fails 4/7 rows | Add `funct` rows `100010` (`110`), `100100` (`000`), `100101` (`001`), `101010` (`111`) |
| 4 | **Ex1 / Ex2** | `rtl/maindec.v:14` | `maindec` | `// TODO: add the rows for lw, sw, beq, addi and j (Table 8 of the manual)` | Only R-type (`000000`) implemented; other opcodes return `9'bxxxxxxxxx`; `tb_maindec` fails 5/6 rows | Add 9-bit `controls` rows for `lw` (`100011`), `sw` (`101011`), `beq` (`000100`), `addi` (`001000`), `j` (`000010`) per Table 8 |
| 5 | **Ex2** | `rtl/controller.v:17` | `controller` | `// TODO: assign pcsrc: the branch is taken when Branch and Zero are both 1` | `pcsrc` undriven (`1'bz`); `tb_controller` fails all 11 rows | `assign pcsrc = branch & zero;` |
| 6 | **Ex3 (Step B)** | `rtl/datapath.v:27` | `datapath` | `// TODO: Step B: rf (we3 = regwrite & en), wrmux, se, srcbmux, alu` | Missing instances; `tb_top` fails elaboration (`Unable to bind dut.mips.dp.rf.rf[i]`) | Instantiate `regfile rf` (`.we3(regwrite & en)`), `mux2 #(5) wrmux`, `signext se`, `mux2 #(32) srcbmux`, `alu alu` |
| 7 | **Ex3 (Step C)** | `rtl/datapath.v:28` | `datapath` | `// TODO: Step C: resmux` | `result` undriven | Instantiate `mux2 #(32) resmux (.d0(aluout), .d1(readdata), .s(memtoreg), .y(result));` |
| 8 | **Ex3 (Step D)** | `rtl/datapath.v:29` | `datapath` | `// TODO: Step D: immsh, pcadd2, pcbrmux, pcmux  (Figure 3; use the wire names declared above)` | `pcnext` undriven (`pc` becomes `x` after reset); `tb_top_manual` times out after 40 cycles | Instantiate `sl2 immsh`, `adder pcadd2`, `mux2 #(32) pcbrmux`, `mux2 #(32) pcmux` |
| 9 | **Ex5** | `board/lab8_top.v:46` | `lab8_top` | `// TODO: wire en = ... (step mode: step; run mode: tick_slow or tick_fast; never during reset)` | Implicit 1-bit wire `en` warning (`1'bz`) | `wire en = ~reset & (SW[17] ? (SW[16] ? tick_fast : tick_slow) : step);` |
| 10 | **Ex5** | `board/lab8_top.v:80-81` | `lab8_top` | `// TODO: display multiplexer: case (SW[15:13]) choosing pc, instr, dataadr, writedata,` / `// TODO: regval, memval, count, readdata (Table 21)` | **Compile/Syntax Error** (`always @(*)` immediately precedes `hex7seg h0` instance on line 82) | Add `case (SW[15:13])` selecting modes `0..7` (`pc`, `instr`, `dataadr`, `writedata`, `regval`, `memval`, `count`, `readdata`) |
| 11 | **Ex6** | `exp6/maindec.v:20, 22` | `maindec` (Exp 6) | `// TODO: bne row (Table 25)` and `// TODO: ori row (Table 25)` | `bne` (`000101`) & `ori` (`001101`) hit `default` (`11'bx`) | Add `6'b000101: controls = 11'b00001000001;` and `6'b001101: controls = 11'b10100000111;` |
| 12 | **Ex6** | `exp6/aludec.v:10` | `aludec` (Exp 6) | `// TODO: aluop 11 -> OR` | `aluop == 2'b11` falls into R-type `default: case (funct)` | Add `2'b11: alucontrol = 3'b001;` |
| 13 | **Ex6** | `exp6/controller.v:17` | `controller` (Exp 6) | `// TODO: pcsrc for beq and bne` | `pcsrc` undriven (`1'bz`); `tb_controller_x` fails all 11 rows | `assign pcsrc = (branch & zero) | (bne & ~zero);` |
| 14 | **Ex6** | `exp6/immext.v:8` | `immext` | `// TODO: sign- or zero-extend a depending on zeroext` | `y` undriven (`32'hzzzzzzzz`) | `assign y = {{16{a[15] & ~zeroext}}, a};` |

---

## 8. Testbench Suite & Test Program Reference Matrix

### 8.1 Complete Testbench Analysis (DUT, Stimulus, PASS Condition, Waveform Signals & Baseline Result)

Baseline runs across all **24 simulation targets** in `sim/run_all.sh` (spanning all 15 testbenches) were executed on the **unmodified** starter files in an isolated temporary directory using **both QuestaSim 2024.3 and Icarus Verilog 12.0** (full log saved at `simulation/questa/logs/baseline_starter_verification.log`; note `vsim -voptargs=+acc` emits one expected informational warning `vopt-10908` because `+acc` disables aggressive signal-stripping optimizations):

| Testbench (`tb/`) | Stage & Waveform | DUT Module(s) | Stimulus & Required Data Files | Exact PASS / Completion Condition | Key Signals to View in QuestaSim | Unmodified Starter Baseline Result |
|---|---|---|---|---|---|---|
| `tb_mux2.v` | Ex1 (WF01) | `mux2 #(4)` | Exhaustive loop `i = 0..511` driving `{s, d1[3:0], d0[3:0]}` (`#1` per vector) | `errors == 0` $\rightarrow$ prints `mux2: 512 tests, 0 errors -> PASS` | `s`, `d0[3:0]`, `d1[3:0]`, `y[3:0]`, `expected[3:0]` | **PASS** (`512 tests, 0 errors` — verified in Questa 2024.3 & Icarus 12.0) |
| `tb_adder.v` | Ex1 | `adder` | 4 directed corner cases (`0+4`, `FFFFFFFC+4`, `20+FFFFFFE0`, `7FFFFFFF+1`) + 1,000 `$random` pairs | `errors == 0` $\rightarrow$ prints `adder: 1004 tests, 0 errors -> PASS` | `a[31:0]`, `b[31:0]`, `y[31:0]` | **PASS** (`1004 tests, 0 errors`) |
| `tb_signext.v` | Ex1 | `signext`, `sl2` | 5 directed 16-bit immediates (`0005`, `7FFF`, `FFF7`, `8000`, `0001`) chained `imm -> signext -> sl2` | `errors == 0` $\rightarrow$ prints `signext/sl2: 0 errors -> PASS` | `imm[15:0]`, `se[31:0]`, `sh[31:0]` | **PASS** (`0 errors`) |
| `tb_flopenr.v` | Ex1 (WF01) | `flopr #(32)`, `flopenr #(32)` | 10 ns `clk`, async `reset` at start & end, `d` transitions (`4`, `44`, `88`), `en = 0` hold check at 35 ns | `errors == 0` $\rightarrow$ prints `flopr/flopenr: 0 errors -> PASS` | `clk`, `reset`, `en`, `d[31:0]`, `q[31:0]` (`flopr`), `qe[31:0]` (`flopenr` holding `0x44` while `en=0`) | **PASS** (`0 errors`) |
| `tb_regfile.v` | Ex1 (WF03) | `regfile` | 10 ns `clk`; writes `i * 0x01010101` to `wa3 = 0..31` (`we3=1`), reads back all 32 simultaneously on `ra1`, `ra2`, `ra3` (`$0` must be `0`), then tests `we3=0` write-inhibit on `$5` (`0xDEADBEEF`) | `errors == 0` $\rightarrow$ prints `regfile: 0 errors -> PASS` | `clk`, `we3`, `wa3`, `wd3`, `ra1`, `rd1`, `ra2`, `rd2`, `ra3`, `rd3`, `dut.rf[0..5]` | **FAIL** (`33 errors` — `regfile.v` has `// TODO`, outputs `z`) |
| `tb_alu.v` | Ex1 (WF02) | `alu` | Reads 16 hex vectors (`104`-bit `ctl_a_b_result_zero`, 0-indexed `#0..#15`) from **`alu.tv`**, covering `AND` (`000`), `OR` (`001`), `ADD` (`010`), `SUB` (`110`), and signed `SLT` (`111`, incl. overflow vectors `#14` `80000000 < 7FFFFFFF` & `#15` `7FFFFFFF < 80000000`) | `errors == 0` across 16 vectors $\rightarrow$ prints `alu: 16 vectors, 0 errors -> PASS` | `alucontrol[2:0]`, `a[31:0]`, `b[31:0]`, `dut.bb`, `dut.sum`, `dut.ovf`, `result[31:0]`, `zero` | **FAIL** (`16 vectors, 16 errors` — `alu.v` has `// TODO`) |
| `tb_aludec.v` | Ex1 | `aludec` | 7 truth-table rows from Table 9 (`aluop = 00, 01` with `funct = xxxxxx`, and `aluop = 10` with 5 R-type `funct` codes) | `errors == 0` $\rightarrow$ prints `aludec: 0 errors -> PASS` | `aluop[1:0]`, `funct[5:0]`, `alucontrol[2:0]` | **FAIL** (`4 errors` — missing `sub`, `and`, `or`, `slt` rows) |
| `tb_maindec.v` | Ex1 | `maindec` | 6 opcode rows from Table 8 (`R-type`, `lw`, `sw`, `beq`, `addi`, `j`), ignoring don't-care (`x`) bits in expected 9-bit vector | `errors == 0` $\rightarrow$ prints `maindec: 0 errors -> PASS` | `op[5:0]`, `regwrite`, `regdst`, `alusrc`, `branch`, `memwrite`, `memtoreg`, `jump`, `aluop[1:0]` | **FAIL** (`5 errors` — only R-type implemented) |
| `tb_mem.v` | Ex1 (WF04) | `imem`, `dmem` | Requires **`memfile.dat`**; prints first 18 words of `imem` (`ia = 0..17`), then writes `dmem[80]=7`, `dmem[84]=CAFEF00D`, `dmem[0]=12345678`, checks both `rd` & `rd2`, checks `we=0` hold and zero-init at `dmem[4]` | Automatic `dmem` check: `errors == 0` $\rightarrow$ prints `dmem: 0 errors -> PASS`; manual check: 18 `imem` lines match `memfile.lst` | `clk`, `ia[5:0]`, `instr[31:0]`, `we`, `a[31:0]`, `wd[31:0]`, `rd[31:0]`, `a2[5:0]`, `rd2[31:0]` | **PASS** (`dmem: 0 errors -> PASS` & 18 `imem` words match `memfile.lst`) |
| `tb_controller.v` | Ex2 (WF06) | `controller` | 11 rows from Table 10 (all 10 base instructions, testing `beq` with `zero=0` and `zero=1`), masking `x` don't-cares | `errors == 0` $\rightarrow$ prints `controller: 11 rows, 0 errors -> PASS` | `op[5:0]`, `funct[5:0]`, `zero`, `branch`, `pcsrc`, `regwrite`, `regdst`, `alusrc`, `memwrite`, `memtoreg`, `jump`, `alucontrol[2:0]` | **FAIL** (`11 rows, 11 errors` — `maindec`, `aludec`, `pcsrc` TODOs) |
| `tb_fetch.v` | Ex3A (WF05) | `fetch` | Requires **`memfile.dat`**; 10 ns `clk`, `reset=1` for 22 ns, prints `cycle, reset, pc, instr` on `negedge clk` for 10 cycles (`cycle = 0..9`) | Manual check: 10 printed rows match **Table 12** (`pc = 0, 0, 0, 4, 8, c, 10, 14, 18, 1c`) | `clk`, `reset`, `pc[31:0]`, `dut.pcplus4[31:0]`, `instr[31:0]` | **PASS** (Matches Table 12 in Questa 2024.3 & Icarus 12.0) |
| `tb_top_manual.v` | Ex4 | `top` (`memfile.dat`) | Requires **`memfile.dat`**; `reset=1` for 22 ns, 10 ns `clk`, prints `cycle, pc, instr, regwrite, writereg, result, memwrite, dataadr, writedata` at `negedge clk` until `memwrite && dataadr === 84` (timeout > 40 cycles) | Prints 16 lines matching **Table 18** and ends with `Wrote 7 to address 84 - compare with the expected value 7` | Full CPU signal list (see WF07 below) | **FAIL** (`Timeout` — `datapath.v` & blocks incomplete) |
| `tb_top.v` | Ex3B–D, Ex4, Ex6 (WF07, WF08) | `top` (`-GPROG=...`) | Parameterized by `PROG` (`prog_b_alu`, `prog_c_mem`, `prog_d_branch`, `memfile`, `fib`, `test_ext`, `lab6_prog1`, `lab6_prog2`); loads `{PROG}.dat` and compares every `negedge clk` against `{PROG}_trace.tv` (`pc`, `instr`, `regwrite`, `writereg`, `result`, `memwrite`, `dataadr`, `writedata`), then dumps non-zero `rf[1..31]` | `errors == 0` across all `n` trace lines $\rightarrow$ prints `<PROG>: <n> instructions checked, 0 errors -> PASS` (except intentional base-CPU failure on `lab6_prog1` at cycle 7 `bne`) | `clk`, `reset`, `pc`, `instr`, `regwrite`, `regdst`, `alusrc`, `branch`, `memwrite`, `memtoreg`, `jump`, `pcsrc`, `zeroext` (Ex6), `alucontrol`, `srca`, `srcb`, `aluout`, `zero`, `writereg`, `result`, `writedata`, `readdata` | **Base `rtl/`:** Questa `vlog` OK $\rightarrow$ **`ELAB_FAIL` (`vopt-7063`: `dut.mips.dp.rf.rf` missing)**; Icarus `COMPILE_ELAB_FAIL`. **`exp6/`:** **FAIL** (`TODO`s in `exp6/` & `rtl/regfile,alu`) |
| `tb_lab8_top.v` | Ex5 (WF09) | `lab8_top` (`N_SLOW=8`, `N_FAST=2`) | Requires **`memfile.dat`** & **`fib.dat`**; 50 MHz `CLOCK_50` (20 ns); tests `KEY[1]` reset, `KEY[0]` single-stepping (1 step -> `PC=4`, 3 steps -> `PC=c`), `SW[15:13]` display modes (`R[7]=3`, `mem[84]=7`, `$s0=0x3db`, `mem[60]=0x262`), fast run (`SW[17:16]=11`), `LEDG[0]` PASS, `LEDG[7]` halted, and `HEX0` 7-seg pattern for `2` (`7'b0100100`) | `errors == 0` across all 10 `expect(...)` checks $\rightarrow$ prints `lab8_top: 0 errors -> PASS` | `CLOCK_50`, `KEY[1:0]`, `SW[17:0]`, `dut.reset`, `dut.step`, `dut.tick_fast`, `dut.en`, `dut.prog`, `dut.pc`, `dut.instr`, `dut.show`, `dut.count`, `LEDR[17:0]`, `LEDG[8:0]`, `HEX7..HEX0` | **VLOG_FAIL** at `board/lab8_top.v:82` (Questa `vlog` `rc=2`: `Checker 'hex7seg' not found` after empty `always @(*)`; Icarus: implicit wire `en` warning + syntax error at line 82) |
| `tb_controller_x.v` | Ex6 | `exp6/controller` | 11 rows from Table 25/28 (`add`, `slt`, `addi`, `lw`, `sw`, `beq` $\times 2$, `bne` $\times 2$ (`zero=0` taken, `zero=1` not taken), `ori`, `j`), masking `x` don't-cares | `errors == 0` $\rightarrow$ prints `controller (Exp. 6): 11 rows, 0 errors -> PASS` | `op`, `funct`, `zero`, `branch`, `dut.bne`, `zeroext`, `pcsrc`, `regwrite`, `regdst`, `alusrc`, `memwrite`, `memtoreg`, `jump`, `alucontrol` | **FAIL** (`11 rows, 11 errors` — `exp6/` `// TODO`s) |

### 8.2 Assembly Test Program Suite (`lab8/prog/`)

All 8 programs were re-assembled and simulated with `python mipsasm.py <prog>.asm` (Python 3.14.7) and verified **100% line-content identical** (`0` normalized-LF differences across all 32 generated `.dat`, `.lst`, `_trace.tv`, and `_final.txt` files; raw byte lengths on Windows differ solely by CRLF vs. LF line endings due to default text-mode `open(..., "w")`):

| Program (`.asm`) | Stage | Static Instructions | Dynamic Cycles Executed | Instructions Exercised | Key Golden Final State (`*_final.txt`) |
|---|---|---:|---:|---|---|
| `prog_b_alu.asm` | Ex3 Step B | 11 | 11 | `addi`, `and`, `or`, `add`, `sub`, `slt`, `$0` write-ignore | `$s2 ($18) = 87 (0x57)`, `$s3 ($19) = -23 (0xffffffe9)`, `$s4 ($20) = 1`, `$s6 ($22) = -32 (0xffffffe0)`, `$s7 ($23) = 55`, `$0 = 0` |
| `prog_c_mem.asm` | Ex3 Step C | 11 | 11 | `addi`, `add`, `sub`, `sw` (+ and `-4` offset), `lw` | `mem[100] (word 25) = 33`, `mem[104] (word 26) = 99`, `mem[108] (word 27) = 132 (0x84)`, `$s5 ($21) = 132` |
| `prog_d_branch.asm` | Ex3 Step D | 9 | 46 | `addi`, `add`, `beq` (10$\times$ not taken, 1$\times$ taken), `j` (backward loop & `j end`), `sw` | `mem[0] (word 0) = 55 (0x37)`, `$t0 ($8) = 55`, `$t1 ($9) = 11`, `$t2 ($10) = 11` |
| `memfile.asm` | Ex4, Ex5, Ex6 (regression) | 18 | 16 | All 10 base instructions (`addi`, `or`, `and`, `add`, `beq` not-taken & taken, `slt`, `sub`, `sw`, `lw`, `j`) | `mem[80] (word 20) = 7`, **`mem[84] (word 21) = 7`** (triggers PASS LED), `$2=7, $3=12, $4=1, $5=11, $7=7` (2 instructions skipped) |
| `fib.asm` | Ex4, Ex5 | 13 | 119 | `addi`, `beq`, `sw`, `add`, `j` (computes $F(0)..F(15)$ + `$s0 = F(16)`) | Words `0..15` store $F(0)=0 \dots F(10)=55 (0x37) \dots F(15)=610 (0x262)$; **`$s0 ($16) = 987 (0x3db)`**; halts at `j end` |
| `test_ext.asm` | Ex6 | 10 | 22 | `ori` (`0x8001` bit-15 zero-ext test & `0x00f0`), `addi`, `add`, `bne` (4$\times$ taken, 1$\times$ not taken), `sw`, `j` | `$t0 ($8) = 0x00008001`, `$t1 ($9) = 0x000080f1`, **`mem[84] (word 21) = 15 (0x0f)`**, **`mem[88] (word 22) = 0x000080f1`** |
| `lab6_prog1.asm` | Ex6 (+ base fail test) | 12 | 11 | `addi`, `add`, `sub`, `sw`, `lw`, `bne` (not taken), `beq` (taken), `j` | `mem[88] (word 22 / 0x58) = 0x33`, **`$s8 ($30) = 0x10`**; on base `rtl/` CPU fails at cycle 7 (`pc=0x1c`, `bne` -> `x` controls) |
| `lab6_prog2.asm` | Ex6 | 12 | 9 | Same as `lab6_prog1` with `beq` & `bne` swapped (`beq` taken immediately) | `mem[88] (word 22 / 0x58) = 0x33`, **`$s8 ($30) = 0`** (both `addi $s8` skipped) |
