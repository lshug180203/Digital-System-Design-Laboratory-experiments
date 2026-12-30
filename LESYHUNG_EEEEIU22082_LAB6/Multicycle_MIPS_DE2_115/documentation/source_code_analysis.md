# Complete Source Code Analysis — Multicycle MIPS Microprocessor on DE2-115 FPGA

**Project Reference:** `DSD_Lab_Manual_MultiCycle_MIPS_FPGA_v6.docx`, `DSD_Lab_MultiCycle_code`, `DE2-115_board_files_v3`, `DE2_115_pin_assignments.csv`  
**Target Hardware:** Terasic DE2-115 (Intel/Altera Cyclone IV E `EP4CE115F29C7`, 50 MHz `CLOCK_50`)  
**Tool Environment Verified:**
- Intel Quartus Prime Lite Edition 24.1std.0 Build 1077 (03/04/2025) — Cyclone IV E (`EP4CE115F29C7`) supported.
- Questa Intel Starter FPGA Edition-64 `vsim` 2024.3 (2024.09 Sep 10 2024) — license configured via `SALT_LICENSE_SERVER`.
- Icarus Verilog 12.0 (`iverilog`, `vvp`) — reference simulator compatibility preserved.
- Python 3.14 — assembler/golden model (`asm.py`), automation, and reporting.
- Verilator — **not installed** in this environment (strict linting performed via Questa `vlog -lint` and `iverilog -Wall` instead; limitation documented).
- USB-Blaster / Physical DE2-115 JTAG — **no JTAG hardware detected** (`jtagconfig` return code 4: `No JTAG hardware available`).

---

## 1. Project Architecture

The supplied codebase implements a 32-bit **Multicycle MIPS Microprocessor** following the Harris & Harris (*Digital Design and Computer Architecture*, Ch. 7) microarchitecture. Unlike a single-cycle MIPS CPU that uses separate instruction and data memories plus dedicated adders for `PC+4` and branch target address (BTA), the multicycle architecture reuses:

1. **One unified 64 × 32-bit memory (`mem.v`)** for both instruction fetch (state `S0`) and data loads/stores (states `S3`, `S5`), selected by `IorD`.
2. **One 32-bit ALU (`alu.v`)** shared across `PC + 4` (`S0`), speculative branch target calculation (`S1`), effective memory address calculation (`S2`), R-type execution (`S6`), branch comparison (`S8`), and `addi` execution (`S9`).
3. **Five non-architectural intermediate registers**: `IR` (`flopenr`, enabled by `IRWrite`), `Data` (`flopr`), `A` (`flopr`), `B` (`flopr`, driving `writedata`), and `ALUOut` (`flopr`), alongside the architectural `PC` (`flopenr`, enabled by `PCEn`) and 32 × 32-bit `regfile`.
4. **A 12-state Moore Finite State Machine (`maindec.v`)** paired with a combinational ALU decoder (`aludec.v`) and PC-enable gate (`pcen = pcwrite | (branch & zero)`).

The repository is organized incrementally to match Lab Exercises 0–12:
- `src/` (19 files): Building blocks (Labs 1–5), staged datapaths `dp_fetch` (Lab 6), `dp_rtype` (Lab 7), `dp_mem` (Lab 8a), complete `datapath` (Lab 8b), `maindec` & `controller` (Lab 9), and integrated `mips` & `top` (Lab 10).
- `tb/` (22 files): 20 testbenches covering every module and lab stage, `ctrl_words.vh` (15-bit FSM control words for Labs 6–8), `alu.tv` (ALU test vectors), and `mips_monitor.v` (protocol assertions + FSM state/transition coverage).
- `fpga/` (15 files, including DE2-115 board files): Lab 0–5/9 interactive demos (`lab_demos.v`, `top_de2_115_lab.v`), Lab 11 hardware-debug processor (`cpu_board.v`, `mips_dbg.v`, `datapath_dbg.v`, `regfile_dbg.v`, `mem_dbg.v`, `debounce.v`, `hex7seg.v`, `top_de2_115.v`), and board constraints (`de2_115.qsf`, `de2_115.sdc`, plus legacy Basys 3 / DE10-Lite files).
- `prog/`: Assembler & cycle-accurate golden model `asm.py`, four assembly programs (`memfile.asm`, `rtype.asm`, `memtest.asm`, `fpga.asm`), and their golden outputs (`memfile.dat`, `cpu_expected.tv`, `cpu_regs.tv`, `cpu_mem.tv`, `cpu_cycles.txt`).
- `bug/`: Two pre-packaged fault-injection RTL files (`maindec_bug1.v` with `PCSrc=00` in `BEQEX`, `datapath_bug2.v` replacing `flopenr` with `flopr` for `instrreg`).
- `logs/`: Reference Icarus Verilog logs from manual preparation (treated strictly as reference only; never substituted for live simulation).

---

## 2. Module Hierarchy

### 2.1 Simulation Top-Level Hierarchy (Lab 10)
```
top (src/top.v)
├── mips (src/mips.v)
│   ├── controller (src/controller.v)
│   │   ├── maindec (src/maindec.v)          [12-state Moore FSM]
│   │   └── aludec  (src/aludec.v)           [ALUOp + funct -> ALUControl]
│   └── datapath (src/datapath.v)
│       ├── pcreg     : flopenr #(32)        [PC, en=pcen]
│       ├── adrmux    : mux2 #(32)           [IorD: PC vs ALUOut]
│       ├── instrreg  : flopenr #(32)        [IR, en=irwrite]
│       ├── datareg   : flopr #(32)          [MDR / Data]
│       ├── regdstmux : mux2 #(5)            [RegDst: rt vs rd]
│       ├── wdmux     : mux2 #(32)           [MemtoReg: ALUOut vs Data]
│       ├── rf        : regfile              [32x32, 2R1W, $0=0]
│       ├── se        : signext              [16 -> 32 sign extension]
│       ├── immsh     : sl2                  [SignImm << 2]
│       ├── areg      : flopr #(32)          [A = RD1]
│       ├── breg      : flopr #(32)          [B = RD2 = writedata]
│       ├── srcamux   : mux2 #(32)           [ALUSrcA: PC vs A]
│       ├── srcbmux   : mux4 #(32)           [ALUSrcB: B, 4, SignImm, SignImm<<2]
│       ├── alu       : alu                  [32-bit AND/OR/ADD/SUB/SLT + Zero]
│       ├── alureg    : flopr #(32)          [ALUOut]
│       └── pcmux     : mux3 #(32)           [PCSrc: ALUResult, ALUOut, PCJump]
└── mem (src/mem.v)                          [64x32 unified memory, $readmemh]
```

### 2.2 FPGA Hardware Top-Level Hierarchies
**Lab 11 (`top_de2_115`):**
```
top_de2_115 (fpga/top_de2_115.v)
├── board : cpu_board #(.DIV(23), .DB(19)) (fpga/cpu_board.v)
│   ├── dbr    : debounce #(19)              [~KEY[0] -> reset, 10.5 ms @ 50 MHz]
│   ├── dbs    : debounce #(19)              [~KEY[1] -> step,  10.5 ms @ 50 MHz]
│   ├── cpu    : mips_dbg (fpga/mips_dbg.v)
│   │   ├── md : maindec (src/maindec.v)
│   │   ├── ad : aludec  (src/aludec.v)
│   │   └── dp : datapath_dbg (fpga/datapath_dbg.v)
│   │       └── rf : regfile_dbg (fpga/regfile_dbg.v) [adds 3rd debug read port]
│   └── memory : mem_dbg (fpga/mem_dbg.v)             [adds 2nd debug read port]
└── h0..h7 : hex7seg (fpga/hex7seg.v)        [8 active-low 7-segment decoders]
```

**Labs 0–5 & 9 (`top_de2_115_lab`):**
```
top_de2_115_lab #(LAB) (fpga/top_de2_115_lab.v)
├── dbr, dbs : debounce #(19)
├── demo     : lab_demos #(LAB) (fpga/lab_demos.v) [generates mux4/flopenr/alu/regfile/mem/maindec]
└── h0..h3   : hex7seg (HEX7..HEX4 forced 7'h7F = OFF)
```

---

## 3. Datapath Architecture

The datapath grows in four verified stages:
1. **`dp_fetch.v` (Lab 6):** `pcreg`, `instrreg`, fixed `adr = pc`, fixed `alu(pc, 4, ADD)` feeding `pcreg`. Demonstrates simultaneous `IR <= Mem[PC]` and `PC <= PC + 4` on the `S0` rising edge.
2. **`dp_rtype.v` (Lab 7):** Adds `regfile`, `regdstmux`, `signext`, `sl2`, `areg`, `breg`, `srcamux`, `srcbmux`, and `alureg` (`ALUOut`). `WD3` is directly `ALUOut` (no `MemtoReg` mux yet).
3. **`dp_mem.v` (Lab 8a):** Adds `adrmux` (`IorD`), `datareg` (`Data`), `wdmux` (`MemtoReg`), and routes `breg` directly to `writedata`.
4. **`datapath.v` (Lab 8b):** Adds `pcmux` (`mux3` driven by `PCSrc[1:0]`: `00` = `ALUResult`, `01` = `ALUOut`, `10` = `{pc[31:28], instr[25:0], 2'b00}`) and exports `zero` to the controller for conditional branch PC gating.

Key arithmetic detail in `src/alu.v`:
- Subtraction uses two's complement `bb = alucontrol[2] ? ~b : b; sum = a + bb + alucontrol[2];`.
- Signed overflow for `a - b` is computed as `ovf = (a[31] ^ b[31]) & (a[31] ^ sum[31])`.
- `SLT` (`alucontrol = 3'b111`) produces `{31'b0, sum[31] ^ ovf}`, guaranteeing overflow-correct signed comparison (e.g., `0x80000000 < 0x7FFFFFFF` yields `1`).
- `Zero` flag is `(result == 32'b0)`.

---

## 4. Controller FSM Architecture

`src/maindec.v` implements a 12-state **Moore FSM** with 4-bit binary state encoding (`state[3:0]` = `4'd0..4'd11`) and 15-bit control word `{PCWrite, MemWrite, IRWrite, RegWrite, ALUSrcA, Branch, IorD, MemtoReg, RegDst, ALUSrcB[1:0], PCSrc[1:0], ALUOp[1:0]}`:

| State | Code | Name | Active Controls | Next State(s) |
|---|---|---|---|---|
| S0 | `0000` | `FETCH` | `PCWrite=1, IRWrite=1, ALUSrcB=01, ALUOp=00` | `S1` |
| S1 | `0001` | `DECODE` | `ALUSrcB=11, ALUOp=00` (speculative BTA) | `S2` (lw/sw), `S6` (R), `S8` (beq), `S9` (addi), `S11` (j) |
| S2 | `0010` | `MEMADR` | `ALUSrcA=1, ALUSrcB=10, ALUOp=00` | `S3` (lw), `S5` (sw) |
| S3 | `0011` | `MEMRD` | `IorD=1` | `S4` |
| S4 | `0100` | `MEMWB` | `RegWrite=1, MemtoReg=1` | `S0` |
| S5 | `0101` | `MEMWR` | `MemWrite=1, IorD=1` | `S0` |
| S6 | `0110` | `RTYPEEX` | `ALUSrcA=1, ALUOp=10` | `S7` |
| S7 | `0111` | `RTYPEWB` | `RegWrite=1, RegDst=1` | `S0` |
| S8 | `1000` | `BEQEX` | `ALUSrcA=1, Branch=1, PCSrc=01, ALUOp=01` | `S0` |
| S9 | `1001` | `ADDIEX` | `ALUSrcA=1, ALUSrcB=10, ALUOp=00` | `S10` |
| S10 | `1010` | `ADDIWB` | `RegWrite=1` | `S0` |
| S11 | `1011` | `JEX` | `PCWrite=1, PCSrc=10` | `S0` |

`src/controller.v` combines `maindec`, `aludec`, and `assign pcen = pcwrite | (branch & zero);`. Total baseline transitions = 17.

---

## 5. Memory Architecture

- `src/mem.v` and `fpga/mem_dbg.v` model a 64-word × 32-bit (`256`-byte) unified RAM array `reg [31:0] RAM [0:63]`.
- Byte address `a[31:0]` is word-indexed via `a[7:2]` (`a[1:0]` ignored because MIPS word accesses are 4-byte aligned; `a[31:8]` ignored due to 64-word size).
- **Read:** Combinational/asynchronous (`assign rd = RAM[a[7:2]]`).
- **Write:** Synchronous on `posedge clk` when `we == 1`.
- **Initialization:** `initial $readmemh(MEMFILE, RAM);`.
- **Memory map of `prog/main` and `prog/fpga`:** Words `0..17` (byte addresses `0x00..0x44`) hold the test program (`word 18` at `0x48` holds `halt: j halt` in `fpga.asm`); words `20..21` (byte addresses `0x50 = 80` and `0x54 = 84`) hold data values written by `sw` (`Mem[80] = 7`, `Mem[84] = 7`).
- **FPGA synthesis implication:** Cyclone IV E M9K embedded memory blocks require synchronous (registered) reads. Because `mem_dbg` uses asynchronous reads (required by the 1-cycle `S0` Fetch and `S3` MemRead timing), Quartus synthesizes `RAM[0:63]` and `rf[31:0]` using logic-element flip-flops and multiplexer trees (~5,400 LEs, ~3,370 FFs, 0 M9K bits).

---

## 6. Instruction Execution Flow

| Instruction Class | Opcode / Funct | State Sequence | Cycles | Key Register Transfers |
|---|---|---|---|---|
| `addi` | `op=001000` | `S0 -> S1 -> S9 -> S10` | 4 | `ALUOut <- A + SignImm`; `R[rt] <- ALUOut` |
| R-type (`add, sub, and, or, slt`) | `op=000000`, `funct=20,22,24,25,2A` | `S0 -> S1 -> S6 -> S7` | 4 | `ALUOut <- A op B`; `R[rd] <- ALUOut` |
| `lw` | `op=100011` | `S0 -> S1 -> S2 -> S3 -> S4` | 5 | `ALUOut <- A + SignImm`; `Data <- Mem[ALUOut]`; `R[rt] <- Data` |
| `sw` | `op=101011` | `S0 -> S1 -> S2 -> S5` | 4 | `ALUOut <- A + SignImm`; `Mem[ALUOut] <- B` |
| `beq` | `op=000100` | `S0 -> S1 -> S8` | 3 | `S1: ALUOut <- PC + SignImm<<2`; `S8: if (A==B) PC <- ALUOut` |
| `j` | `op=000010` | `S0 -> S1 -> S11` | 3 | `PC <- {PC[31:28], instr[25:0], 2'b00}` |

In the standard 16-instruction benchmark (`prog/memfile.asm`):
- 3 `addi` (12 cyc) + 7 R-type (28 cyc) + 1 `lw` (5 cyc) + 2 `sw` (8 cyc) + 2 `beq` (6 cyc) + 1 `j` (3 cyc) = **62 cycles**, **CPI = 62 / 16 = 3.875**, executing 16 of the 18 stored words (`0x24` skipped by taken `beq`, `0x40` skipped by `j end`).

---

## 7. FPGA Wrapper Architecture

- **`fpga/debounce.v`:** 2-FF synchronizer (`sync[1:0]`) followed by an `N`-bit stability counter (`cnt`). Output `q` changes only when `sync[1]` differs from `q` for `2^N` consecutive board clocks (`N=19` at 50 MHz -> `10.486 ms`).
- **`fpga/hex7seg.v`:** Combinational decoder mapping 4-bit hex `0..F` to active-low `{g,f,e,d,c,b,a}`. Every case is covered via `default` (no latch).
- **`fpga/cpu_board.v`:**
  - Clocking: `div` increments at `CLOCK_50`; `cpu_clk = run ? div[DIV] : step`. On DE2-115 (`DIV=23`), `f_cpu = 50 MHz / 2^24 = 2.980 Hz` (period `335.54 ms`), completing 62 cycles in ~`20.8 s`.
  - **Clocking caveat:** `cpu_clk` is a combinational/generated clock derived from logic (`div[23]` muxed with `step`). Quartus TimeQuest will report an unconstrained generated clock / clock-skew warning; per manual guidelines, this clocking architecture is preserved for Lab 11 and thoroughly analyzed, with a clock-enable architecture documented separately.
  - Debug observability: 8-way display mux (`sel = SW[7:5]`): `000=PC`, `001=IR`, `010=ALUOut`, `011=R[addr]`, `100=Mem[addr*4]`, `101=cycles`, `110=adr`, `111=writedata`.
  - Completion indicator: `done` latches high on `posedge cpu_clk` when `memwrite && adr == 84 && writedata == 7`.
- **`fpga/top_de2_115.v`:** Active-low `KEY[0]`/`KEY[1]` are inverted (`~KEY[0]`, `~KEY[1]`) before `cpu_board #(.DIV(23), .DB(19))`. All 32 bits of `value` drive `HEX7..HEX0` directly without display multiplexing; `LEDR = {8'b0, done, mw, cclk, 3'b0, state}`.
- **Pin verification:** Cross-checking all 106 pin assignments in `DE2-115_board_files_v3/de2_115.qsf` against the official `DE2_115_pin_assignments.csv` yields **106/106 exact matches (0 mismatches)**.

---

## 8. Existing Bugs, Incomplete Items, and Observations

Inspecting all files reveals no functional bugs in the baseline 10-instruction RTL, **but identifies the following critical gaps, risks, and required laboratory completions**:

1. **DE2-115 QSF Top-Level Entity Default (`de2_115.qsf` line 8):** Default is `TOP_LEVEL_ENTITY top_de2_115_lab`. Using it directly for Lab 11 without changing `TOP_LEVEL_ENTITY` to `top_de2_115` compiles the wrong top-level! Separate Quartus configurations are needed for Lab 0 (`top_de2_115_lab`) and Lab 11 (`top_de2_115`).
2. **`cpu_board.v` Default Parameters:** Defaults are `DIV=24, DB=20` (for 100 MHz Basys 3). `top_de2_115.v` correctly overrides them to `DIV=23, DB=19` for 50 MHz DE2-115.
3. **`mem.v` / `mem_dbg.v` Uninitialized Words (`RAM[18..63]`):** `memfile.dat` contains only 18 (or 19) words; words `19..63` are uninitialized (`x` in simulation; `0` or don't-care in Quartus synthesis unless padded). In QuestaSim, `$readmemh` emits a warning when the file has fewer words than the memory array (`0:63`) — harmless in simulation, and worth noting for Quartus `$readmemh` synthesis verification!
4. **QuestaSim Portability of Existing Testbenches:**
   - Several testbenches (`tb_alu`, `tb_aludec`, `tb_mux2/3/4`, `tb_signext_sl2`, `tb_regfile`, `tb_mem`, `tb_maindec`, `tb_controller`, `tb_top`, `tb_lab_demos`) do NOT call `$dumpfile`/`$dumpvars` (Icarus VCD only) — in QuestaSim, WLF logging (`log -r /*`) captures all signals natively without modifying RTL!
   - Relative file paths inside testbenches (`"alu.tv"`, `"memfile.dat"`, `"../prog/main/memfile.dat"`, `"../prog/fpga/memfile.dat"`) depend on the simulator's working directory (`sim/`). QuestaSim scripts must copy/reference the exact memory/vector files cleanly.
   - `tb_mux2/3/4` and `tb_signext_sl2` run exhaustive loops (`262,144` iterations at `#1` each -> `262,144 ns`), which need `run -all` in QuestaSim rather than a fixed short run time.
   - `tb_alu` reads `alu.tv` which currently has 16 vectors; Lab 3 explicitly requires adding additional signed-overflow `SLT` test vectors.
5. **Lab 12 Extension Missing (Expected):** The baseline processor supports 10 instructions (`add, sub, and, or, slt, addi, lw, sw, beq, j`). No Lab 12 extension (`bne`/`ori`/`jal`/`jr`/`lui`), extended golden model, directed test program, extended monitor assertions, or 3-bug injection campaign has been implemented yet.
6. **Lab 11 Generated-Clock Timing Warning & Optional Clock-Enable Enhancement:** `de2_115.sdc` constrains only `CLOCK_50`; `cpu_clk` is unconstrained, and Quartus will report unconstrained clock paths.
7. **QuestaSim / Icarus Lint Warnings to Check:**
   - `maindec.v` sets `default: nextstate = 4'bx;` and `default: controls = 15'bx;` (good for synthesis don't-care optimization, but in `lab_demos.v` LAB=4 `wire unused = |rd2;` and unused bits in `mem.v`/`sl2.v`/`top_de2_115.v` should be audited with `vlog -lint` and `iverilog -Wall`).

---

## 9. Required Modifications

1. **Lab 3:** Append additional signed-overflow `SLT` test vectors to `tb/alu.tv` (preserving all 16 original vectors) and add waveform-friendly testbench runs.
2. **Lab 1–11 Verification:** Build a complete QuestaSim simulation suite (`simulation/questa/compile.do`, `run_all.do`, `wave.do`, plus individual `wf01..wf08` scripts) alongside full Icarus Verilog regression (`simulation/iverilog/`), running all 20 baseline testbenches plus `tb_top +cov` and generating authentic waveform captures.
3. **Lab 0 & Lab 11 FPGA Implementation:** Create clean Quartus Prime projects for DE2-115:
   - `quartus/` dedicated to `top_de2_115` (Lab 11 complete processor with `prog/fpga/memfile.dat`, `de2_115.qsf` pins verified against `DE2_115_pin_assignments.csv`, `de2_115.sdc`).
   - `quartus_lab0/` for `top_de2_115_lab` (`LAB=0`, verifying Lab 0 switch-to-LED/7-seg synthesis cleanly without mixing top-levels).
   - Also document the clock-enable alternative (`fpga/cpu_board_clken.v` optional enhancement) while keeping `top_de2_115` + `cpu_board` strictly faithful to the manual.
4. **Lab 12 Processor Extension (`bne` — Branch if Not Equal, opcode `6'b000101`):**
   - Extend `src/maindec.v` with `BNE = 6'b000101`, state `BNEEX = 4'd12` (`S12`), and output `bne` (16-bit control word).
   - Extend `src/controller.v` and `fpga/mips_dbg.v` with `pcen = pcwrite | (branch & zero) | (bne & ~zero);`.
   - Extend `tb/tb_maindec.v`, `tb/tb_controller.v`, `tb/mips_monitor.v` (13 states / 19 transitions coverage + `bne` assertion), and `prog/asm.py` (assembler + golden simulator support for `bne`).
   - Create directed test program `prog/bne_test.asm` (testing taken forward `bne`, not-taken `bne`, backward loop `bne`, plus all 10 baseline instructions) and verify BOTH original `prog/main` (16 instructions, 62 cycles, CPI = 3.875) AND `prog/bne_test` pass with 0 errors and full coverage!
   - Run 3 deliberate bug injections in `verification/bug_injection/` (including bugs in both baseline and `bne` logic) and record exact failure transcripts.
   - Compile extended `top_de2_115` in Quartus Prime for DE2-115 and generate `.sof` + full reports.

---

## 10. Dependencies Between RTL Modules and Testbenches

| Lab | Testbench | DUT | Required RTL / Support Files |
|---|---|---|---|
| 1 | `tb_mux2` | `mux2` | `src/mux2.v` |
| 1 | `tb_mux3` | `mux3` | `src/mux3.v` |
| 1 | `tb_mux4` | `mux4` | `src/mux4.v` |
| 1 | `tb_signext_sl2` | `signext`, `sl2` | `src/signext.v`, `src/sl2.v` |
| 2 | `tb_flopr` | `flopr` | `src/flopr.v` |
| 2 | `tb_flopenr` | `flopenr` | `src/flopenr.v` |
| 3 | `tb_alu` | `alu` | `src/alu.v`, `tb/alu.tv` |
| 3 | `tb_aludec` | `aludec` | `src/aludec.v` |
| 4 | `tb_regfile` | `regfile` | `src/regfile.v` |
| 5 | `tb_mem` | `mem` | `src/mem.v`, `prog/main/memfile.dat` |
| 6 | `tb_dp_fetch` | `dp_fetch` | `src/dp_fetch.v`, `flopenr.v`, `alu.v`, `mem.v`, `prog/main/memfile.dat` |
| 7 | `tb_dp_rtype` | `dp_rtype` | `src/dp_rtype.v`, `tb/ctrl_words.vh`, `aludec.v`, `CORE`, `prog/rtype/*` |
| 8a | `tb_dp_mem` | `dp_mem` | `src/dp_mem.v`, `tb/ctrl_words.vh`, `aludec.v`, `CORE`, `prog/memtest/*` |
| 8b | `tb_dp_full` | `datapath` | `src/datapath.v`, `tb/ctrl_words.vh`, `aludec.v`, `CORE`, `prog/main/*` |
| 9 | `tb_maindec_manual` | `maindec` | `src/maindec.v` |
| 9 | `tb_maindec` | `maindec` | `src/maindec.v` |
| 9 | `tb_controller` | `controller` | `src/controller.v`, `src/maindec.v`, `src/aludec.v` |
| 10 | `tb_top_manual` | `top` | `src/top.v`, `mips.v`, `controller.v`, `maindec.v`, `datapath.v`, `CORE`, `prog/main/memfile.dat` |
| 10 | `tb_top` | `top` | Above + `tb/mips_monitor.v`, `prog/main/cpu_{expected,regs,mem}.tv` |
| 0–5,9 | `tb_lab_demos` | `lab_demos` | `fpga/lab_demos.v`, `mux4.v`, `flopenr.v`, `alu.v`, `regfile.v`, `mem.v`, `maindec.v`, `prog/main/memfile.dat` |
| 11 | `tb_cpu_board` | `cpu_board` | `fpga/cpu_board.v`, `mips_dbg.v`, `datapath_dbg.v`, `regfile_dbg.v`, `mem_dbg.v`, `debounce.v`, `maindec.v`, `CORE`, `prog/fpga/memfile.dat` |
| 11+ | `tb_top_de2_115` (new) | `top_de2_115` | Above + `fpga/top_de2_115.v`, `fpga/hex7seg.v` |
| 12 | `tb_bne_ext` / `tb_top` | `top` (extended) | Extended `maindec.v`, `controller.v`, `mips_monitor.v`, `prog/bne_test/*` |

*(Where `CORE` = `flopr.v`, `flopenr.v`, `mux2.v`, `mux3.v`, `mux4.v`, `sl2.v`, `signext.v`, `alu.v`, `aludec.v`, `regfile.v`, `mem.v`.)*
