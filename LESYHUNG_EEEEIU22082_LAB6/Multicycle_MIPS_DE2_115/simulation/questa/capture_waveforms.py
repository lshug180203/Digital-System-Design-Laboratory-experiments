#!/usr/bin/env python3
"""Launch genuine QuestaSim 2024.3 GUI for each WLF waveform, apply its .do config,
resize/maximize the undocked Wave window FIRST (via two-step flag handshake) so
wave zoom range fills 100% of the viewport cleanly, capture an authentic PNG screenshot,
and write a per-waveform explanation file (<name>_explanation.md)."""
import subprocess
import time
import os
import sys
import ctypes
import ctypes.wintypes as wt
from PIL import Image

VSIM = r"C:\altera_lite\24.1std\questa_fse\win64\vsim.exe"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WLFDIR = os.path.join(ROOT, "simulation", "questa", "waveforms")
SHOTDIR = os.path.join(ROOT, "simulation", "questa", "screenshots")
os.makedirs(SHOTDIR, exist_ok=True)

# Each tuple: (name, wlf_name, big_window, zoom_range_tcl, signals_and_cursors_tcl, explanation_md)
WAVEFORMS = [
    (
        "WF01_building_blocks",
        "tb_building_blocks_wave.wlf",
        False,
        "0ns 58ns",
        """
add wave -divider "WF01 - Building Blocks: flopenr (Lab 2), mux4, signext, sl2 (Lab 1)"
add wave -radix binary /tb_building_blocks_wave/clk /tb_building_blocks_wave/reset /tb_building_blocks_wave/en
add wave -radix hex /tb_building_blocks_wave/d /tb_building_blocks_wave/q
add wave -divider "4:1 Mux (Lab 1)"
add wave -radix binary /tb_building_blocks_wave/sel
add wave -radix hex /tb_building_blocks_wave/d0 /tb_building_blocks_wave/d1 /tb_building_blocks_wave/d2 /tb_building_blocks_wave/d3 /tb_building_blocks_wave/mux_y
add wave -divider "SignExt & Shift-Left-2 (Lab 1)"
add wave -radix hex /tb_building_blocks_wave/imm /tb_building_blocks_wave/signimm /tb_building_blocks_wave/signimm_sl2
wave cursor add -time 16ns -name "Load 4 / sel=01 / se(-9)"
wave cursor add -time 26ns -name "Hold en=0 / sel=10"
wave cursor add -time 46ns -name "Load 8 / sel=10"
wave cursor add -time 53ns -name "Async Reset"
""",
        """# WF01 — Building Blocks (`flopenr`, `mux4`, `signext`, `sl2`)
- **Testbench / WLF:** `tb_building_blocks_wave.wlf` (Labs 1 & 2)
- **Screenshot:** `../screenshots/WF01_building_blocks.png`
- **Signals Shown:** `clk`, `reset`, `en`, `d`, `q` (`flopenr #(32)`); `sel`, `d0..d3`, `mux_y` (`mux4 #(32)`); `imm`, `signimm`, `signimm_sl2` (`signext`, `sl2`).
- **Verification Proof:**
  1. `flopenr`: Held at `00000000` during `reset=1`; loads `00000004` at `15 ns` (`en=1`); holds `00000004` across `25 ns` and `35 ns` when `en=0` despite `d=00000008`; loads `00000008` at `45 ns` (`en=1`); clears asynchronously at `52 ns` mid-cycle when `reset=1`.
  2. `mux4`: Routes `d0..d3` cleanly for `sel = 00, 01, 10, 11` with zero glitches or latches.
  3. `signext` & `sl2`: Sign-extends `0005 -> 00000005` (`<<2 = 00000014`), `fff7 (-9) -> fffffff7` (`<<2 = ffffffdc`), `8000 -> ffff8000` (`<<2 = fffe0000`), and `7fff -> 00007fff` (`<<2 = 0001fffc`).
""",
    ),
    (
        "WF02a_alu_overflow_slt",
        "tb_alu.wlf",
        False,
        "0ns 20ns",
        """
add wave -divider "WF02a - 32-bit ALU & Signed-Overflow SLT (Lab 3, 20 Vectors)"
add wave -radix unsigned /tb_alu/n
add wave -radix binary /tb_alu/alucontrol /tb_alu/zero /tb_alu/dut/ovf
add wave -radix hex /tb_alu/a /tb_alu/b /tb_alu/result /tb_alu/exp_result
wave cursor add -time 14500ps -name "SLT ovf #14 (80000000<7fffffff)"
wave cursor add -time 16500ps -name "SLT ovf #16 (80000000<00000001)"
""",
        """# WF02a — 32-Bit ALU & Signed-Overflow SLT (`alu`)
- **Testbench / WLF:** `tb_alu.wlf` (Lab 3, 20 vectors including 6 signed-overflow SLT cases)
- **Screenshot:** `../screenshots/WF02a_alu_overflow_slt.png`
- **Signals Shown:** `n`, `alucontrol`, `zero`, `dut/ovf`, `a`, `b`, `result`, `exp_result`.
- **Verification Proof:**
  - All 5 operations (`000` AND, `001` OR, `010` ADD, `110` SUB, `111` SLT) match `exp_result` across all 20 vectors with 0 errors.
  - At cursor `14 ns` (vector `#14`: `a=80000000`, `b=7fffffff`) and active cursor `16 ns` (vector `#16`: `a=80000000`, `b=00000001`), `ovf=1` corrects `sum[31]` via `sum[31] ^ ovf` so `result=00000001` (`zero=0`), proving overflow-safe signed comparison.
""",
    ),
    (
        "WF02b_aludec",
        "tb_aludec.wlf",
        False,
        "0ns 7ns",
        """
add wave -divider "WF02b - ALU Decoder Truth Table (Lab 3)"
add wave -radix binary /tb_aludec/aluop /tb_aludec/funct /tb_aludec/alucontrol
wave cursor add -time 500ps -name "ALUOp=00 -> ADD(010)"
wave cursor add -time 1500ps -name "ALUOp=01 -> SUB(110)"
wave cursor add -time 6500ps -name "ALUOp=10,slt -> SLT(111)"
""",
        """# WF02b — ALU Decoder (`aludec`)
- **Testbench / WLF:** `tb_aludec.wlf` (Lab 3)
- **Screenshot:** `../screenshots/WF02b_aludec.png`
- **Signals Shown:** `aluop`, `funct`, `alucontrol`.
- **Verification Proof:**
  - Verifies all 7 truth-table rows: `aluop=00 -> 010` (ADD for `lw`/`sw`/`addi`, cursor `0 ns`), `aluop=01 -> 110` (SUB for `beq`/`bne`, cursor `1 ns`), and `aluop=10` decoding `funct` for `add` (`100000->010`), `sub` (`100010->110`), `and` (`100100->000`), `or` (`100101->001`), and `slt` (`101010->111`, active cursor `6 ns`).
""",
    ),
    (
        "WF03_regfile",
        "tb_regfile.wlf",
        False,
        "305ns 358ns",
        """
add wave -divider {WF03 - 32x32 Register File Dual-Port Readback & R0 Protection (Lab 4)}
add wave -radix binary /tb_regfile/clk /tb_regfile/we3
add wave -radix unsigned /tb_regfile/wa3 /tb_regfile/ra1 /tb_regfile/ra2
add wave -radix hex /tb_regfile/wd3 /tb_regfile/rd1 /tb_regfile/rd2
wave cursor add -time 315ns -name {Write R31=1f1f1f1f}
wave cursor add -time 326ns -name {Dual Read R10/R21}
wave cursor add -time 356ns -name {we3=0 Hold R5=05050505}
""",
        """# WF03 — 32×32 Register File (`regfile`)
- **Testbench / WLF:** `tb_regfile.wlf` (Lab 4)
- **Screenshot:** `../screenshots/WF03_regfile.png`
- **Signals Shown:** `clk`, `we3`, `wa3`, `ra1`, `ra2`, `wd3`, `rd1`, `rd2`.
- **Verification Proof:**
  - Registers `$1..$31` are written synchronously on `posedge clk` (`wa3=31, wd3=1f1f1f1f` at `315 ns`), while `$0` always reads `00000000`.
  - Simultaneous combinational reads on `ra1` and `ra2` return independent register values (`326 ns`).
  - At active cursor `356 ns`, after a rising edge with `we3=0, wa3=5, wd3=deadbeef`, reading `ra1=5` confirms `rd1=05050505` (write enable properly blocks modification).
""",
    ),
    (
        "WF04_unified_memory",
        "tb_mem.wlf",
        False,
        "0ns 107ns",
        """
add wave -divider "WF04 - Unified 64x32 Instruction/Data Memory (Lab 5)"
add wave -radix binary /tb_mem/clk /tb_mem/we
add wave -radix hex /tb_mem/a /tb_mem/wd /tb_mem/rd
wave cursor add -time 2500ps -name "Prog Word 2 (2067fff7)"
wave cursor add -time 50ns -name "Write Word 24 (a=0x60)"
wave cursor add -time 100500ps -name "Readback Word 24 (a0000018)"
""",
        """# WF04 — Unified 64×32 Instruction/Data Memory (`mem`)
- **Testbench / WLF:** `tb_mem.wlf` (Lab 5)
- **Screenshot:** `../screenshots/WF04_unified_memory.png`
- **Signals Shown:** `clk`, `we`, `a`, `wd`, `rd`.
- **Verification Proof:**
  - Program words `0..3` (`a = 0x00..0x0C`) read `20020005, 2003000c, 2067fff7, 00e22025` asynchronously from `memfile.dat` (cursor `2 ns`).
  - Data words `20..29` (`a = 0x50..0x74`) are written synchronously with `we=1` (`A0000014..A000001D`, cursor `50 ns`) and read back verbatim (active cursor `100 ns`: `a=00000060 -> rd=a0000018`) without disturbing program memory.
""",
    ),
    (
        "WF05_fetch_datapath",
        "tb_dp_fetch.wlf",
        False,
        "0ns 86ns",
        """
add wave -divider "WF05 - Datapath Stage 1: Instruction Fetch Path (Lab 6)"
add wave -radix binary /tb_dp_fetch/clk /tb_dp_fetch/reset /tb_dp_fetch/pcen /tb_dp_fetch/irwrite
add wave -radix hex /tb_dp_fetch/pc /tb_dp_fetch/adr /tb_dp_fetch/readdata /tb_dp_fetch/instr /tb_dp_fetch/dut/aluresult
wave cursor add -time 15ns -name "Fetch 0 (S0)"
wave cursor add -time 25ns -name "Hold 0 (en=0)"
wave cursor add -time 35ns -name "Fetch 1 (S0)"
wave cursor add -time 55ns -name "Fetch 2 (S0)"
""",
        """# WF05 — Datapath Stage 1: Fetch Path (`dp_fetch`)
- **Testbench / WLF:** `tb_dp_fetch.wlf` (Lab 6)
- **Screenshot:** `../screenshots/WF05_fetch_datapath.png`
- **Signals Shown:** `clk`, `reset`, `pcen`, `irwrite`, `pc`, `adr`, `readdata`, `instr`, `dut/aluresult`.
- **Verification Proof:**
  - On each FETCH rising edge (`15, 35, 55, 75 ns`) with `pcen=1, irwrite=1`, `IR` latches `readdata = Mem[PC]` while `PC` advances to `aluresult = PC + 4` (`0 -> 4 -> 8 -> c -> 10`).
  - On alternating HOLD edges (`25, 45, 65 ns`) with `pcen=0, irwrite=0`, both `PC` and `IR` remain unchanged.
""",
    ),
    (
        "WF06a_controller_fsm",
        "tb_maindec.wlf",
        True,
        "10ns 280ns",
        """
add wave -divider "WF06a - Main Controller Moore FSM Across All 7 Instruction Paths (Lab 9 & Lab 12)"
add wave -radix binary /tb_maindec/clk /tb_maindec/reset /tb_maindec/op
add wave -radix unsigned /tb_maindec/state /tb_maindec/dut/nextstate
add wave -radix binary /tb_maindec/pcwrite /tb_maindec/memwrite /tb_maindec/irwrite /tb_maindec/regwrite
add wave -radix binary /tb_maindec/alusrca /tb_maindec/branch /tb_maindec/bne /tb_maindec/iord /tb_maindec/memtoreg /tb_maindec/regdst
add wave -radix binary /tb_maindec/alusrcb /tb_maindec/pcsrc /tb_maindec/aluop
wave cursor add -time 60ns -name "LW S4 MemWB"
wave cursor add -time 170ns -name "BEQ S8 (branch=1)"
wave cursor add -time 270ns -name "BNE S12 (bne=1)"
""",
        """# WF06a — Main Controller Moore FSM (`maindec`)
- **Testbench / WLF:** `tb_maindec.wlf` (Labs 9 & 12)
- **Screenshot:** `../screenshots/WF06a_controller_fsm.png`
- **Signals Shown:** `clk`, `reset`, `op`, `state`, `nextstate`, and all 16 Moore control outputs (`pcwrite` through `aluop`, including `bne`).
- **Verification Proof:**
  - Covers all 7 instruction paths: `lw` (`S0-S1-S2-S3-S4`, cursor `60 ns`), `sw` (`S0-S1-S2-S5`), R-type (`S0-S1-S6-S7`), `beq` (`S0-S1-S8`, cursor `170 ns`, `branch=1`), `addi` (`S0-S1-S9-S10`), `j` (`S0-S1-S11`, `pcsrc=10`), and Lab 12 `bne` (`S0-S1-S12`, active cursor `270 ns`, `state=12, bne=1, alusrca=1, pcsrc=01, aluop=01`).
""",
    ),
    (
        "WF06b_controller_pcen",
        "tb_controller.wlf",
        False,
        "10ns 111ns",
        """
add wave -divider "WF06b - Integrated Controller: PCEn Gating & ALUControl (Lab 9 & Lab 12)"
add wave -radix binary /tb_controller/clk /tb_controller/reset /tb_controller/op /tb_controller/funct /tb_controller/zero
add wave -radix unsigned /tb_controller/dut/md/state
add wave -radix binary /tb_controller/dut/branch /tb_controller/dut/bne /tb_controller/pcen /tb_controller/alucontrol
wave cursor add -time 40ns -name {BEQ S8 z=0 -> pcen=0}
wave cursor add -time 41ns -name {BEQ S8 z=1 -> pcen=1}
wave cursor add -time 108ns -name {BNE S12 z=0 -> pcen=1}
""",
        """# WF06b — Integrated Controller (`controller`: `PCEn` & `ALUControl`)
- **Testbench / WLF:** `tb_controller.wlf` (Labs 9 & 12)
- **Screenshot:** `../screenshots/WF06b_controller_pcen.png`
- **Signals Shown:** `clk`, `reset`, `op`, `funct`, `zero`, `state`, `branch`, `bne`, `pcen`, `alucontrol`.
- **Verification Proof:**
  - Confirms `pcen = pcwrite | (branch & zero) | (bne & ~zero)` and `alucontrol` generation across `beq` (`40 ns` `z=0->pcen=0`, `41 ns` `z=1->pcen=1`, `alucontrol=110`), R-type `sub` (`z=1->pcen=0`), and `bne` (active cursor `108 ns` `z=0->pcen=1`, `110–111 ns` `z=1->pcen=0`, `alucontrol=110`).
""",
    ),
    (
        "WF07a_processor_full",
        "tb_top_manual.wlf",
        True,
        "15ns 635ns",
        """
add wave -divider "WF07a - Complete Multicycle MIPS Processor (Full 62-Cycle Program, Lab 10)"
add wave -radix binary /tb_top_manual/clk /tb_top_manual/reset
add wave -radix unsigned /tb_top_manual/dut/mips/c/md/state
add wave -radix hex /tb_top_manual/dut/mips/dp/pc /tb_top_manual/dut/mips/dp/instr
add wave -radix hex /tb_top_manual/dut/mips/dp/srca /tb_top_manual/dut/mips/dp/srcb /tb_top_manual/dut/mips/dp/aluresult /tb_top_manual/dut/mips/dp/aluout
add wave -radix binary /tb_top_manual/dut/mips/regwrite /tb_top_manual/memwrite
add wave -radix unsigned /tb_top_manual/dut/mips/dp/writereg
add wave -radix hex /tb_top_manual/dut/mips/dp/wd3 /tb_top_manual/adr /tb_top_manual/writedata /tb_top_manual/dut/readdata
wave cursor add -time 60ns -name "addi R2=5 (S10)"
wave cursor add -time 355ns -name "beq taken -> 0x28 (S8)"
wave cursor add -time 630ns -name "sw Mem[84]=7 (S5)"
""",
        """# WF07a — Complete Multicycle MIPS Processor (Full 62-Cycle Benchmark)
- **Testbench / WLF:** `tb_top_manual.wlf` (Lab 10)
- **Screenshot:** `../screenshots/WF07a_processor_full.png`
- **Signals Shown:** `clk`, `reset`, `state`, `pc`, `instr`, `srca`, `srcb`, `aluresult`, `aluout`, `regwrite`, `memwrite`, `writereg`, `wd3`, `adr`, `writedata`, `readdata`.
- **Verification Proof:**
  - Full 16-instruction, 62-cycle execution (`CPI = 3.875`) from reset release (`22 ns`) through `addi $2=5` (`60 ns`), taken `beq` to `0x28` (`355 ns`), and final store `Mem[84]=7` (`630 ns`, `state=5, memwrite=1, adr=00000054, writedata=00000007`).
""",
    ),
    (
        "WF07b_processor_lw_j_sw",
        "tb_top_manual.wlf",
        True,
        "515ns 635ns",
        """
add wave -divider {WF07b - Lab 10 Final Sequence: lw (R2=7), j end (0x44), sw (Mem84=7)}
add wave -radix binary /tb_top_manual/clk /tb_top_manual/reset
add wave -radix unsigned /tb_top_manual/dut/mips/c/md/state
add wave -radix hex /tb_top_manual/dut/mips/dp/pc /tb_top_manual/dut/mips/dp/instr
add wave -radix hex /tb_top_manual/dut/mips/dp/aluresult /tb_top_manual/dut/mips/dp/aluout
add wave -radix binary /tb_top_manual/dut/mips/regwrite /tb_top_manual/memwrite /tb_top_manual/dut/mips/c/iord
add wave -radix unsigned /tb_top_manual/dut/mips/dp/writereg
add wave -radix hex /tb_top_manual/dut/mips/dp/wd3 /tb_top_manual/adr /tb_top_manual/writedata /tb_top_manual/dut/readdata
wave cursor add -time 565ns -name "S4 MemWB R2=7"
wave cursor add -time 595ns -name "S11 Jump -> 0x44"
wave cursor add -time 630ns -name "S5 MemWrite 84=7"
""",
        """# WF07b — Complete Processor Final Execution (`lw`, `j`, `sw`)
- **Testbench / WLF:** `tb_top_manual.wlf` (Lab 10, zoomed `515–635 ns`)
- **Screenshot:** `../screenshots/WF07b_processor_lw_j_sw.png`
- **Signals Shown:** `state`, `pc`, `instr`, `aluresult`, `aluout`, `regwrite`, `memwrite`, `iord`, `writereg`, `wd3`, `adr`, `writedata`, `readdata`.
- **Verification Proof:**
  1. `lw $2, 80($0)` (`8c020050`): traverses `S0->S1->S2(0x50)->S3(iord=1, rd=7)->S4(regwrite=1, writereg=2, wd3=7)` at `565 ns`.
  2. `j end` (`08000011`): enters `S11` at `595 ns` and loads `PC=0x44`, skipping `0x40`.
  3. `sw $2, 84($0)` (`ac020054`): traverses `S0->S1->S2(0x54)->S5(iord=1, memwrite=1, adr=0x54, writedata=7)` at `630 ns`.
""",
    ),
    (
        "WF07c_processor_first_and_branch",
        "tb_top_manual.wlf",
        True,
        "260ns 375ns",
        """
add wave -divider "WF07c - Lab 10 Branch Execution: beq Not-Taken & beq Taken"
add wave -radix binary /tb_top_manual/clk /tb_top_manual/reset
add wave -radix unsigned /tb_top_manual/dut/mips/c/md/state
add wave -radix hex /tb_top_manual/dut/mips/dp/pc /tb_top_manual/dut/mips/dp/instr
add wave -radix hex /tb_top_manual/dut/mips/dp/srca /tb_top_manual/dut/mips/dp/srcb /tb_top_manual/dut/mips/dp/aluresult /tb_top_manual/dut/mips/dp/aluout
add wave -radix binary /tb_top_manual/dut/mips/zero /tb_top_manual/dut/mips/c/branch /tb_top_manual/dut/mips/c/pcen
wave cursor add -time 285ns -name "beq NT (z=0, pcen=0)"
wave cursor add -time 355ns -name "beq Taken (z=1, pcen=1 -> 0x28)"
""",
        """# WF07c — Complete Processor Branch Execution (`beq` Not-Taken & Taken)
- **Testbench / WLF:** `tb_top_manual.wlf` (Lab 10, zoomed `260–375 ns`)
- **Screenshot:** `../screenshots/WF07c_processor_first_and_branch.png`
- **Signals Shown:** `state`, `pc`, `instr`, `srca`, `srcb`, `aluresult`, `aluout`, `zero`, `branch`, `pcen`.
- **Verification Proof:**
  - At `285 ns`, `beq $5, $7, end` (`10a7000a`) computes `0xB - 0x3 = 8` (`zero=0`), holding `pcen=0` so `PC` stays `0x1C` (not taken).
  - At `355 ns`, `beq $4, $0, around` (`10800001`) computes `0 - 0 = 0` (`zero=1`), asserting `pcen=1` so `PC` loads `ALUOut = 0x00000028` (taken, skipping `0x24`).
""",
    ),
    (
        "WF08a_fpga_step_mode",
        "tb_cpu_board.wlf",
        True,
        "350ns 1200ns",
        """
add wave -divider "WF08a - DE2-115 FPGA Wrapper (cpu_board): STEP Mode First addi (Lab 11)"
add wave -radix binary /tb_cpu_board/clk /tb_cpu_board/btn_reset /tb_cpu_board/btn_step /tb_cpu_board/run /tb_cpu_board/cclk
add wave -radix unsigned /tb_cpu_board/state /tb_cpu_board/dut/cycles
add wave -radix hex /tb_cpu_board/dut/pc /tb_cpu_board/dut/instr /tb_cpu_board/dut/aluout
add wave -radix binary /tb_cpu_board/sel
add wave -radix unsigned /tb_cpu_board/addr
add wave -radix hex /tb_cpu_board/value
wave cursor add -time 460ns -name "Press 1 -> S1"
wave cursor add -time 660ns -name "Press 2 -> S9"
wave cursor add -time 860ns -name "Press 3 -> S10"
wave cursor add -time 1060ns -name "Press 4 -> S0 (cyc=4)"
""",
        """# WF08a — DE2-115 FPGA Wrapper: STEP Mode (`cpu_board`)
- **Testbench / WLF:** `tb_cpu_board.wlf` (Lab 11, zoomed `350–1200 ns`)
- **Screenshot:** `../screenshots/WF08a_fpga_step_mode.png`
- **Signals Shown:** `clk`, `btn_reset`, `btn_step`, `run`, `cclk`, `state`, `cycles`, `pc`, `instr`, `aluout`, `sel`, `addr`, `value`.
- **Verification Proof:**
  - With `run=0`, each debounced `btn_step` press generates exactly one rising edge on `cclk`, stepping `addi $2, $0, 5` cleanly through `S0 -> S1 (460 ns) -> S9 (660 ns) -> S10 (860 ns) -> S0 (1060 ns)` with `PC=00000004`, `IR=20020005`, `cycles=4`, and `R[2]=5`.
""",
    ),
    (
        "WF08b_fpga_run_mode_done",
        "tb_cpu_board.wlf",
        True,
        "5350ns 5850ns",
        """
add wave -divider "WF08b - DE2-115 FPGA Wrapper (cpu_board): RUN Mode Completion & Done LED (Lab 11)"
add wave -radix binary /tb_cpu_board/clk /tb_cpu_board/run /tb_cpu_board/cclk
add wave -radix unsigned /tb_cpu_board/state /tb_cpu_board/dut/cycles
add wave -radix hex /tb_cpu_board/dut/pc /tb_cpu_board/dut/instr /tb_cpu_board/dut/adr /tb_cpu_board/dut/writedata
add wave -radix binary /tb_cpu_board/mw /tb_cpu_board/done /tb_cpu_board/sel
add wave -radix unsigned /tb_cpu_board/addr
add wave -radix hex /tb_cpu_board/value
wave cursor add -time 5780ns -name "S5 Mem[84]=7 (mw=1)"
wave cursor add -time 5820ns -name "Done=1 (cyc=62, R[2]=7)"
""",
        """# WF08b — DE2-115 FPGA Wrapper: RUN Mode Completion & `Done` LED (`cpu_board`)
- **Testbench / WLF:** `tb_cpu_board.wlf` (Lab 11, zoomed `5350–5850 ns`)
- **Screenshot:** `../screenshots/WF08b_fpga_run_mode_done.png`
- **Signals Shown:** `clk`, `run`, `cclk`, `state`, `cycles`, `pc`, `instr`, `adr`, `writedata`, `mw`, `done`, `sel`, `addr`, `value`.
- **Verification Proof:**
  - With `run=1`, the divider drives `cclk` automatically until cycle 62 (`5780 ns`) when `sw $2, 84($0)` asserts `mw=1` with `adr=00000054` and `writedata=00000007`, latching `done=1` (`LEDR[9]`) and allowing readback of `R[2]=7, R[7]=7, Mem[80]=7, Mem[84]=7, cycles=62`.
""",
    ),
    (
        "WF09_dp_rtype_lab7",
        "tb_dp_rtype.wlf",
        False,
        "120ns 326ns",
        """
add wave -divider "WF09 - Lab 7 Datapath Stage 2: R-Type & addi Execution (dp_rtype)"
add wave -radix binary /tb_dp_rtype/clk /tb_dp_rtype/reset
add wave -radix ascii /tb_dp_rtype/sname
add wave -radix hex /tb_dp_rtype/dut/pc /tb_dp_rtype/dut/instr /tb_dp_rtype/dut/srca /tb_dp_rtype/dut/srcb /tb_dp_rtype/dut/aluresult /tb_dp_rtype/dut/aluout
add wave -radix unsigned /tb_dp_rtype/dut/writereg
add wave -radix binary /tb_dp_rtype/dut/regwrite
wave cursor add -time 148ns -name "or S6 (3|5=7)"
wave cursor add -time 158ns -name "or S7 R4=7"
wave cursor add -time 238ns -name "add S7 R5=0xB"
""",
        """# WF09 — Datapath Stage 2: R-Type & `addi` (`dp_rtype`)
- **Testbench / WLF:** `tb_dp_rtype.wlf` (Lab 7)
- **Screenshot:** `../screenshots/WF09_dp_rtype_lab7.png`
- **Signals Shown:** `clk`, `reset`, `sname`, `pc`, `instr`, `srca`, `srcb`, `aluresult`, `aluout`, `writereg`, `regwrite`.
- **Verification Proof:**
  - Demonstrates R-type execution (`or`, `and`, `add`, `slt`, `sub`) cycling `S0->S1->S6->S7`, computing `ALUOut` in S6 and writing destination `rd` in S7 (`$4=7`, `$5=4`, `$5=0xB`, `$6=0`, `$7=0xFFFFFFFD`).
""",
    ),
    (
        "WF10a_dp_mem_lw_sw_lab8a",
        "tb_dp_mem.wlf",
        True,
        "90ns 225ns",
        """
add wave -divider "WF10a - Lab 8a Datapath Stage 3: sw & lw Memory Operations (dp_mem)"
add wave -radix binary /tb_dp_mem/clk /tb_dp_mem/reset
add wave -radix ascii /tb_dp_mem/sname
add wave -radix hex /tb_dp_mem/dut/pc /tb_dp_mem/adr /tb_dp_mem/writedata /tb_dp_mem/readdata /tb_dp_mem/dut/data /tb_dp_mem/dut/aluout /tb_dp_mem/dut/wd3
add wave -radix unsigned /tb_dp_mem/dut/writereg
add wave -radix binary /tb_dp_mem/dut/regwrite /tb_dp_mem/dut/iord /tb_dp_mem/dut/memtoreg
wave cursor add -time 118ns -name {S5 sw Mem(0x50)=0x0c}
wave cursor add -time 198ns -name {S3 lw rd=0x0c}
wave cursor add -time 208ns -name {S4 lw R4<-0x0c}
""",
        """# WF10a — Datapath Stage 3a: `sw` and `lw` (`dp_mem`)
- **Testbench / WLF:** `tb_dp_mem.wlf` (Lab 8a, zoomed `90–225 ns`)
- **Screenshot:** `../screenshots/WF10a_dp_mem_lw_sw_lab8a.png`
- **Signals Shown:** `sname`, `pc`, `adr`, `writedata`, `readdata`, `data` (MDR), `aluout`, `wd3`, `writereg`, `regwrite`, `iord`, `memtoreg`.
- **Verification Proof:**
  - `sw` (`118 ns`, S5): `iord=1` drives `adr=ALUOut=0x50` while `writedata=0x0c` writes to data memory.
  - `lw` (`198 ns`, S3 -> `208 ns`, S4): `iord=1` reads `readdata=0x0c` into `data` (MDR), then `memtoreg=1, regwrite=1` writes `wd3=0x0c` into `$4`.
""",
    ),
    (
        "WF10b_dp_full_beq_lab8b",
        "tb_dp_full.wlf",
        False,
        "245ns 360ns",
        """
add wave -divider "WF10b - Lab 8b Complete Datapath: beq Not-Taken & Taken (datapath)"
add wave -radix binary /tb_dp_full/clk /tb_dp_full/reset
add wave -radix ascii /tb_dp_full/sname
add wave -radix hex /tb_dp_full/dut/pc /tb_dp_full/dut/instr /tb_dp_full/dut/srca /tb_dp_full/dut/srcb /tb_dp_full/dut/aluresult /tb_dp_full/dut/aluout /tb_dp_full/dut/pcnext
add wave -radix binary /tb_dp_full/zero /tb_dp_full/pcen
wave cursor add -time 268ns -name "beq NT (z=0, pcen=0)"
wave cursor add -time 338ns -name "beq Taken (z=1, pcen=1 -> 0x28)"
""",
        """# WF10b — Datapath Stage 3b: `beq` Not-Taken & Taken (`datapath`)
- **Testbench / WLF:** `tb_dp_full.wlf` (Lab 8b, zoomed `245–360 ns`)
- **Screenshot:** `../screenshots/WF10b_dp_full_beq_lab8b.png`
- **Signals Shown:** `sname`, `pc`, `instr`, `srca`, `srcb`, `aluresult`, `aluout`, `pcnext`, `zero`, `pcen`.
- **Verification Proof:**
  - At `268 ns` (S8), `beq $5, $7, end` has `zero=0 -> pcen=0`, leaving `PC = 0x1C` (not taken).
  - At `338 ns` (S8), `beq $4, $0, around` has `zero=1 -> pcen=1`, loading `PC <- ALUOut = 0x28` (speculative BTA from S1).
""",
    ),
    (
        "WF10c_dp_full_jump_lab8b",
        "tb_dp_full.wlf",
        False,
        "545ns 626ns",
        """
add wave -divider "WF10c - Lab 8b Complete Datapath: j Target Concatenation & Final sw (datapath)"
add wave -radix binary /tb_dp_full/clk /tb_dp_full/reset
add wave -radix ascii /tb_dp_full/sname
add wave -radix hex /tb_dp_full/dut/pc /tb_dp_full/dut/instr /tb_dp_full/dut/pcnext /tb_dp_full/adr /tb_dp_full/writedata
add wave -radix binary /tb_dp_full/pcen
wave cursor add -time 578ns -name {S11 j end (pcnext=0x44)}
wave cursor add -time 618ns -name {S5 sw Mem(0x54)=7}
""",
        """# WF10c — Datapath Stage 3b: Jump (`j`) & Final Store (`datapath`)
- **Testbench / WLF:** `tb_dp_full.wlf` (Lab 8b, zoomed `545–626 ns`)
- **Screenshot:** `../screenshots/WF10c_dp_full_jump_lab8b.png`
- **Signals Shown:** `sname`, `pc`, `instr`, `pcnext`, `adr`, `writedata`, `pcen`.
- **Verification Proof:**
  - At `578 ns` (`S11`), `j end` (`08000011`) asserts `pcen=1` with `pcsrc=10`, forming `pcnext = {PC[31:28], instr[25:0], 2'b00} = 0x00000044` and jumping directly to `end: sw $2, 84($0)` (`618 ns`, `adr=0x54, writedata=7`).
""",
    ),
    (
        "WF11_lab12_bne_extension",
        "tb_top_bne.wlf",
        True,
        "130ns 630ns",
        """
add wave -divider "WF11 - Lab 12 BNE Extension: Forward Taken, 3x Backward Loop, Exit Not-Taken"
add wave -radix binary /tb_top/clk /tb_top/reset
add wave -radix unsigned /tb_top/dut/mips/c/md/state
add wave -radix hex /tb_top/dut/mips/dp/pc /tb_top/dut/mips/dp/instr
add wave -radix binary /tb_top/dut/mips/c/bne /tb_top/dut/mips/zero /tb_top/dut/mips/c/pcen
add wave -radix hex /tb_top/dut/mips/dp/aluresult /tb_top/dut/mips/dp/aluout /tb_top/dut/mips/dp/wd3
add wave -radix binary /tb_top/dut/mips/regwrite /tb_top/memwrite
add wave -radix unsigned /tb_top/dut/mips/dp/writereg
wave cursor add -time 165ns -name "BNE Fwd Taken (S12)"
wave cursor add -time 275ns -name "BNE Loop Back #1"
wave cursor add -time 605ns -name "BNE Exit NT (z=1, pcen=0)"
""",
        """# WF11 — Lab 12 `bne` Extension (`prog/bne_test.asm`)
- **Testbench / WLF:** `tb_top_bne.wlf` (Lab 12, zoomed `130–630 ns`)
- **Screenshot:** `../screenshots/WF11_lab12_bne_extension.png`
- **Signals Shown:** `state`, `pc`, `instr`, `bne`, `zero`, `pcen`, `aluresult`, `aluout`, `wd3`, `regwrite`, `memwrite`, `writereg`.
- **Verification Proof:**
  1. Forward taken `bne $2, $3, loop` (`14430001`) at `165 ns`: `state=12, bne=1, zero=0 -> pcen=1`, jumping to `0x14` (skipping trap at `0x10`).
  2. Backward loop `bne $2, $0, loop` (`1440fffd`) at `275 ns` repeats 3 times while `$3` accumulates `4+3+2+1=10`.
  3. Loop exit at `605 ns` (`$2 == 0`): `state=12, bne=1, zero=1 -> pcen=0`, falling through cleanly to `0x20`.
""",
    ),
]


def grab_hwnd_printwindow(hwnd):
    """Render target HWND directly into an off-screen bitmap via Win32 PrintWindow
    (PW_RENDERFULLCONTENT=2) so overlapping foreground windows never occlude QuestaSim."""
    user32 = ctypes.windll.user32
    gdi32 = ctypes.windll.gdi32
    rect = wt.RECT()
    user32.GetWindowRect(hwnd, ctypes.byref(rect))
    w = rect.right - rect.left
    h = rect.bottom - rect.top
    hwnd_dc = user32.GetWindowDC(hwnd)
    mfc_dc = gdi32.CreateCompatibleDC(hwnd_dc)
    bmp = gdi32.CreateCompatibleBitmap(hwnd_dc, w, h)
    old = gdi32.SelectObject(mfc_dc, bmp)
    res = user32.PrintWindow(hwnd, mfc_dc, 2)
    if not res:
        res = user32.PrintWindow(hwnd, mfc_dc, 0)

    class BITMAPINFOHEADER(ctypes.Structure):
        _fields_ = [
            ("biSize", wt.DWORD), ("biWidth", wt.LONG), ("biHeight", wt.LONG),
            ("biPlanes", wt.WORD), ("biBitCount", wt.WORD), ("biCompression", wt.DWORD),
            ("biSizeImage", wt.DWORD), ("biXPelsPerMeter", wt.LONG), ("biYPelsPerMeter", wt.LONG),
            ("biClrUsed", wt.DWORD), ("biClrImportant", wt.DWORD),
        ]

    bmi = BITMAPINFOHEADER()
    bmi.biSize = ctypes.sizeof(BITMAPINFOHEADER)
    bmi.biWidth = w
    bmi.biHeight = -h
    bmi.biPlanes = 1
    bmi.biBitCount = 32
    bmi.biCompression = 0
    buf = ctypes.create_string_buffer(w * h * 4)
    gdi32.GetDIBits(mfc_dc, bmp, 0, h, buf, ctypes.byref(bmi), 0)
    img = Image.frombuffer("RGB", (w, h), buf, "raw", "BGRX", 0, 1)

    gdi32.SelectObject(mfc_dc, old)
    gdi32.DeleteObject(bmp)
    gdi32.DeleteDC(mfc_dc)
    user32.ReleaseDC(hwnd, hwnd_dc)
    if w > 32 and h > 32:
        img = img.crop((8, 1, w - 8, h - 8))
    return img


def capture_one(name, wlf_name, big_win, zoom_rng, do_body, expl_md):
    wlf_path = os.path.join(WLFDIR, wlf_name).replace("\\", "/")
    do_path = os.path.join(WLFDIR, f"{name}.do")
    expl_path = os.path.join(WLFDIR, f"{name}_explanation.md")
    out_png = os.path.join(SHOTDIR, f"{name}.png")

    opened_flag = os.path.join(WLFDIR, "_opened.flag")
    resized_flag = os.path.join(WLFDIR, "_resized.flag")
    ready_flag = os.path.join(WLFDIR, "_ready.flag")
    for fl in (opened_flag, resized_flag, ready_flag):
        if os.path.exists(fl):
            os.remove(fl)

    # Save per-waveform explanation markdown (Section 5 requirement)
    with open(expl_path, "w", encoding="utf-8") as ef:
        ef.write(expl_md.strip() + "\n")

    # Save clean reusable .do in waveforms/
    reusable_do = (
        "view -undock wave\n"
        + do_body.strip()
        + "\nconfigure wave -rowmargin 4\n"
        "configure wave -namecolwidth 250\n"
        "configure wave -valuecolwidth 115\n"
        "configure wave -signalnamewidth 1\n"
        "configure wave -timelineunits ns\n"
        f"wave zoom range {zoom_rng}\n"
        "wave refresh\n"
    )
    with open(do_path, "w", encoding="ascii") as f:
        f.write(reusable_do)

    # Two-step handshake Tcl:
    # 1) Undock & add signals -> write _opened.flag
    # 2) Poll for _resized.flag -> THEN run wave zoom range -> write _ready.flag
    opened_tcl = opened_flag.replace("\\", "/")
    resized_tcl = resized_flag.replace("\\", "/")
    ready_tcl = ready_flag.replace("\\", "/")
    run_do_path = os.path.join(WLFDIR, "_run_capture.do")
    handshake_tcl = f"""
view -undock wave
{do_body.strip()}
configure wave -rowmargin 4
configure wave -namecolwidth 250
configure wave -valuecolwidth 115
configure wave -signalnamewidth 1
configure wave -timelineunits ns
proc _wait_resize {{}} {{
    if {{[file exists "{resized_tcl}"]}} {{
        update
        wave zoom range {zoom_rng}
        wave refresh
        after 900 {{
            update
            set fh [open "{ready_tcl}" w]
            puts $fh ok
            close $fh
        }}
    }} else {{
        after 200 _wait_resize
    }}
}}
after 600 {{
    update
    set fh [open "{opened_tcl}" w]
    puts $fh ok
    close $fh
    _wait_resize
}}
"""
    with open(run_do_path, "w", encoding="ascii") as f:
        f.write(handshake_tcl)

    proc = subprocess.Popen([VSIM, "-gui", "-view", wlf_path, "-do", run_do_path.replace("\\", "/")])

    # Wait for _opened.flag
    deadline = time.time() + 25.0
    while not os.path.exists(opened_flag) and time.time() < deadline:
        time.sleep(0.25)

    user32 = ctypes.windll.user32
    user32.SetProcessDPIAware()
    SW_MAXIMIZE = 3
    best = None

    @ctypes.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
    def enum_cb(hwnd, lparam):
        nonlocal best
        if user32.IsWindowVisible(hwnd):
            n = user32.GetWindowTextLengthW(hwnd)
            if n > 0:
                buf = ctypes.create_unicode_buffer(n + 1)
                user32.GetWindowTextW(hwnd, buf, n + 1)
                t = buf.value
                if t == "Wave" or t.startswith("Wave -") or t.strip() == "Wave":
                    best = (hwnd, t)
        return True

    for _ in range(12):
        user32.EnumWindows(enum_cb, 0)
        if best:
            break
        time.sleep(0.4)

    ok = False
    if best:
        hwnd, title = best
        if big_win:
            user32.ShowWindow(hwnd, SW_MAXIMIZE)
        else:
            user32.ShowWindow(hwnd, 1)
            user32.MoveWindow(hwnd, 50, 50, 1660, 740, True)
        time.sleep(0.6)
        # Signal Questa that resizing is complete so it applies wave zoom range to final geometry!
        with open(resized_flag, "w", encoding="ascii") as rf:
            rf.write("resized\n")

        deadline2 = time.time() + 20.0
        while not os.path.exists(ready_flag) and time.time() < deadline2:
            time.sleep(0.25)
        time.sleep(0.4)

        img = grab_hwnd_printwindow(hwnd)
        img.save(out_png)
        print(f"CAPTURED {name}: {img.size} (title={title!r}) -> {out_png}")
        ok = True
    else:
        print(f"FAILED to find Wave window for {name}")

    subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
    for tmp in (opened_flag, resized_flag, ready_flag, run_do_path):
        if os.path.exists(tmp):
            try:
                os.remove(tmp)
            except OSError:
                pass
    time.sleep(0.6)
    return ok


if __name__ == "__main__":
    only = set(sys.argv[1:]) if len(sys.argv) > 1 else None
    passed = 0
    total = 0
    for item in WAVEFORMS:
        name = item[0]
        if only and name not in only:
            continue
        total += 1
        if capture_one(*item):
            passed += 1
    print(f"Done: {passed}/{total} genuine QuestaSim screenshots + explanations captured.")
    sys.exit(0 if passed == total else 1)
