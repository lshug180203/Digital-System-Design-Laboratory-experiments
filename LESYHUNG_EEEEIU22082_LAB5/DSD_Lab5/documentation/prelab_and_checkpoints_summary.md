# DSD Lab 5 — Pre-Lab Solutions & Checkpoints Summary (CP1 – CP6 + Bonus)

> **Naming Reminder:** All Verilog modules, directories, and Quartus project identifiers retain `lab8` (`lab8/`, `lab8_top.v`, `lab8_board.v`, `lab8.sdc`) to match the starter code and testbenches, while the laboratory assignment is referred to as **Lab 5** per `DSD Lab 5_ Single_Cycle_Microprocessor Design_updated_16_11_2026.docx`. Confirm cover-sheet / submission archive naming (`Lab 5` vs. `Lab 8`) with your TA.

---

## Part 1: Pre-Lab Questions — Complete Solutions & Explanations

### Pre-Lab Question 1: Machine Code Translation (Verified Against Table 17)

Translate into 32-bit hexadecimal machine code, showing every binary field:

1. **`addi $7, $3, -9`** (I-type: `op[31:26] | rs[25:21] | rt[20:16] | imm[15:0]`)
   - `op` (`addi`) = `8` = `6'b001000`
   - `rs` (`$3`, source base register) = `3` = `5'b00011`
   - `rt` (`$7`, destination register for I-type) = `7` = `5'b00111`
   - `imm` (`-9` in 16-bit two's complement: $2^{16} - 9 = 65527 = \text{0xFFF7}$) = `16'b1111_1111_1111_0111`
   - **32-bit binary:** `001000_00011_00111_1111111111110111` = `0010_0000_0110_0111_1111_1111_1111_0111`
   - **Hexadecimal:** **`0x2067FFF7`** *(Matches Table 17, address `0x08`: `2067fff7`)*

2. **`or $4, $7, $2`** (R-type: `op[31:26] | rs[25:21] | rt[20:16] | rd[15:11] | shamt[10:6] | funct[5:0]`)
   - `op` (R-type) = `0` = `6'b000000`
   - `rs` (`$7`, first operand) = `7` = `5'b00111`
   - `rt` (`$2`, second operand) = `2` = `5'b00010`
   - `rd` (`$4`, destination register) = `4` = `5'b00100`
   - `shamt` = `0` = `5'b00000`
   - `funct` (`or`) = `0x25` (`37`) = `6'b100101`
   - **32-bit binary:** `000000_00111_00010_00100_00000_100101` = `0000_0000_1110_0010_0010_0000_0010_0101`
   - **Hexadecimal:** **`0x00E22025`** *(Matches Table 17, address `0x0c`: `00e22025`)*

3. **`sw $7, 68($3)`** (I-type: `op[31:26] | rs[25:21] | rt[20:16] | imm[15:0]`)
   - `op` (`sw`) = `43` (`0x2B`) = `6'b101011`
   - `rs` (`$3`, base address register) = `3` = `5'b00011`
   - `rt` (`$7`, source store-data register) = `7` = `5'b00111`
   - `imm` (`+68` = `0x0044`) = `16'b0000_0000_0100_0100`
   - **32-bit binary:** `101011_00011_00111_0000000001000100` = `1010_1100_0110_0111_0000_0000_0100_0100`
   - **Hexadecimal:** **`0xAC670044`** *(Matches Table 17, address `0x34`: `ac670044`)*

4. **`beq $4, $0, around`** (where `around` is two instructions after `beq`, i.e., `beq` at `PC = 0x20`, next sequential instruction at `PC + 4 = 0x24`, skipped instruction at `0x24`, and `around` at `0x28`):
   - I-type: `op` (`beq`) = `4` = `6'b000100`
   - `rs` (`$4`) = `4` = `5'b00100`; `rt` (`$0`) = `0` = `5'b00000`
   - Branch word offset: $\text{imm} = \frac{\text{Target} - (\text{PC} + 4)}{4} = \frac{\text{0x28} - \text{0x24}}{4} = +1 = \text{0x0001}$ = `16'b0000_0000_0000_0001`
   - **32-bit binary:** `000100_00100_00000_0000000000000001` = `0001_0000_1000_0000_0000_0000_0000_0001`
   - **Hexadecimal:** **`0x10800001`** *(Matches Table 17, address `0x20`: `10800001`)*

---

### Pre-Lab Question 2: Main Decoder Truth Table (Table 8)

| Instruction | `op[5:0]` | `RegWrite` | `RegDst` | `ALUSrc` | `Branch` | `MemWrite` | `MemtoReg` | `Jump` | `ALUOp[1:0]` | 9-bit RTL `controls` (`X -> 0`) |
|---|---|---|---|---|---|---|---|---|---|---|
| **R-type** | `000000` | `1` | `1` | `0` | `0` | `0` | `0` | `0` | `10` | `9'b110000010` |
| **`lw`** | `100011` | `1` | `0` | `1` | `0` | `0` | `1` | `0` | `00` | `9'b101001000` |
| **`sw`** | `101011` | `0` | `X` | `1` | `0` | `1` | `X` | `0` | `00` | `9'b001010000` |
| **`beq`** | `000100` | `0` | `X` | `0` | `1` | `0` | `X` | `0` | `01` | `9'b000100001` |
| **`addi`** | `001000` | `1` | `0` | `1` | `0` | `0` | `0` | `0` | `00` | `9'b101000000` |
| **`j`** | `000010` | `0` | `X` | `X` | `X` | `0` | `X` | `1` | `XX` | `9'b000000100` |

*Note on `j` (`000010`):* Because `Jump = 1` makes `pcmux` select `{pcplus4[31:28], instr[25:0], 2'b00}` unconditionally (bypassing `pcbrmux`), `Branch` and `ALUOp` are architectural don't-cares (`X`), while `RegWrite = 0` and `MemWrite = 0` **must** be `0` to prevent corrupting registers or memory. Setting all `X` bits to `0` gives `9'b000000100`.

---

### Pre-Lab Question 3: Control Signals & Active Datapath for `lw $2, 80($0)`

Instruction encoding at `PC = 0x38` in `memfile.asm`: **`0x8C020050`** (`op = 100011`, `rs = 00000` (`$0`), `rt = 00010` (`$2`), `imm = 16'h0050` = `80`).

- **Control Signals:**
  - `RegWrite = 1` (writes loaded word into `$2` on next rising clock edge)
  - `RegDst = 0` (`wrmux` selects `rt = instr[20:16] = 5'd2` as `writereg`)
  - `ALUSrc = 1` (`srcbmux` selects 32-bit sign-extended immediate `signimm = 32'h00000050` as `srcb`)
  - `Branch = 0` $\rightarrow$ `PCSrc = Branch & Zero = 0` (`pcbrmux` selects `pcplus4 = 0x3C`)
  - `MemWrite = 0` (data memory is read-only during `lw`)
  - `MemtoReg = 1` (`resmux` selects `readdata` from `dmem` rather than `aluout`)
  - `Jump = 0` (`pcmux` selects `pcnextbr = pcplus4 = 0x3C`)
  - `ALUOp = 2'b00` $\rightarrow$ `ALUControl = 3'b010` (ALU performs addition `srca + srcb`)
- **Active Datapath Signal Flow (Figure 3):**
  1. **Fetch:** `pcreg` outputs `pc = 0x00000038` $\rightarrow$ `imem` (`a = pc[7:2] = 6'd14`) outputs `instr = 0x8C020050`; in parallel `pcadd1` computes `pcplus4 = 0x0000003C`.
  2. **Decode & Immediate Extension:** `instr[31:26]` feeds `controller`; `instr[25:21] = 5'd0` addresses `rf.ra1` producing `srca = 0x00000000`; `instr[20:16] = 5'd2` goes to `wrmux.d0` (`s = RegDst = 0` $\rightarrow$ `writereg = 5'd2`); `instr[15:0] = 16'h0050` passes through `signext se` producing `signimm = 0x00000050`.
  3. **Address Calculation:** `srcbmux` (`s = ALUSrc = 1`) selects `srcb = 0x00000050`; `alu` (`alucontrol = 010`) computes `aluout = 0x00000000 + 0x00000050 = 0x00000050` (`80`).
  4. **Memory Read:** `dmem` receives byte address `a = aluout = 0x00000050` (word index `a[7:2] = 6'd20`) with `we = 0` and combinationally outputs `readdata = 0x00000007`.
  5. **Writeback & Next PC:** `resmux` (`s = MemtoReg = 1`) selects `result = readdata = 0x00000007`; on the next `posedge clk` (with `we3 = regwrite & en = 1`), `rf[2] <= 0x00000007` and `pcreg` updates `pc <= pcnext = 0x0000003C`. *(Note: `rf.ra2`/`rd2`/`writedata`, `immsh`, and `pcadd2` toggle in hardware but their outputs are discarded by `srcbmux`, `dmem(we=0)`, and `pcbrmux(s=0)`.)*

---

### Pre-Lab Question 4: Why `beq` Subtracts & Branch Target at `0x20` with `imm = 1`

1. **Why `beq` subtracts:** Two 32-bit binary numbers `R[rs]` and `R[rt]` are equal if and only if their difference is identically zero: $R[rs] = R[rt] \iff R[rs] - R[rt] = 0$ (no 32-bit subtraction wrap-around can produce `0` unless the operands have identical bit patterns). Setting `ALUSrc = 0` and `ALUOp = 2'b01` (`ALUControl = 3'b110`, subtract) computes `result = srca - srcb`. The ALU asserts `zero = (result == 32'b0)`, and the controller asserts `pcsrc = branch & zero`.
2. **Branch target calculation for `beq` at `PC = 0x20` with `imm = 1`:**
   - First, `pcadd1` computes `PC + 4 = 0x20 + 4 = 0x24` (MIPS branch offsets are relative to the **next** sequential instruction `PC + 4`).
   - Next, `signext` sign-extends `16'h0001` to `signimm = 32'h00000001`, and `sl2` shifts left by 2 bits (`× 4` bytes/word) to obtain `signimmsh = 32'h00000004`.
   - Finally, `pcadd2` adds `pcbranch = pcplus4 + signimmsh = 0x00000024 + 0x00000004 = 0x00000028` (`around` in `memfile.asm`, skipping `0x24`).

---

### Pre-Lab Question 5: 64-Word Data Memory Addressing & Unaligned Address `0x57`

1. **Word-selecting bits:** Because `dmem` contains $64 = 2^6$ words and each 32-bit word occupies $4 = 2^2$ bytes, the 6-bit word index is **`a[7:2]`** (selecting words `0..63`, corresponding to aligned byte addresses `0x00, 0x04, ..., 0xFC`).
2. **What happens with byte address `0x57`:**
   - In binary, `0x57 = 8'b0101_0111` (`87` decimal).
   - Bits `a[7:2] = 6'b010101 = 21` decimal ($21 \times 4 = 84 = \text{0x54}$), while the low byte-offset bits `a[1:0] = 2'b11` (and upper bits `a[31:8]`) are **completely ignored** by `RAM[a[7:2]]`.
   - Unlike a commercial MIPS CPU (which raises an Address Error Exception `AdEL`/`AdES` when `a[1:0] != 2'b00`), this simplified lab `dmem` silently truncates `0x57` down to **word 21 (`mem[84]`, byte address `0x54`)**, reading or overwriting the aligned 32-bit word at `0x54`.

---

### Pre-Lab Question 6: Predicted First Eight Executed Instructions of `memfile.asm`

| Cycle | PC (hex) | Machine Code | Assembly Instruction | Register Written & Value | Memory Write |
|---:|---|---|---|---|---|
| **0** | `0x00` | `20020005` | `addi $2, $0, 5` | `$2 = 5` (`0x00000005`) | None (`memwrite = 0`) |
| **1** | `0x04` | `2003000c` | `addi $3, $0, 12` | `$3 = 12` (`0x0000000C`) | None |
| **2** | `0x08` | `2067fff7` | `addi $7, $3, -9` | `$7 = 12 + (-9) = 3` (`0x00000003`) | None |
| **3** | `0x0c` | `00e22025` | `or $4, $7, $2` | `$4 = 3 \| 5 = 7` (`0x00000007`) | None |
| **4** | `0x10` | `00642824` | `and $5, $3, $4` | `$5 = 12 \ \&\ 7 = 4` (`0x00000004`) | None |
| **5** | `0x14` | `00a42820` | `add $5, $5, $4` | `$5 = 4 + 7 = 11` (`0x0000000B`) | None |
| **6** | `0x18` | `10a7000a` | `beq $5, $7, end` | None (`11 != 3` $\rightarrow$ not taken, next `PC = 0x1c`) | None |
| **7** | `0x1c` | `0064202a` | `slt $4, $3, $4` | `$4 = (12 < 7) ? 1 : 0 = 0` (`0x00000000`) | None |

---

## Part 2: Stage-by-Stage Checkpoints (CP1 – CP6) & Understanding Questions

### Checkpoint CP1 — Experiment 1: Building Blocks
- **Changed Files:** `lab8/rtl/regfile.v`, `lab8/rtl/alu.v`, `lab8/rtl/aludec.v`, `lab8/rtl/maindec.v`.
- **Verification:** All 9 unit testbenches (`tb_mux2`, `tb_adder`, `tb_signext`, `tb_flopenr`, `tb_regfile`, `tb_alu`, `tb_aludec`, `tb_maindec`, `tb_mem`) **PASS** with `0` errors in both QuestaSim 2024.3 and Icarus Verilog 12.0 (`-Wall`, 0 warnings).
- **Signed `slt` Explanation (`0x80000000 < 0x00000001`):**
  - `a = 0x80000000` ($-2^{31} = -2,147,483,648$, `a[31] = 1`), `b = 0x00000001` ($+1$, `b[31] = 0`).
  - Mathematically $-2^{31} < +1$ is **TRUE (`1`)**.
  - Inside the ALU (`alucontrol = 3'b111`), `bb = ~b = 0xFFFFFFFE`, `sum = 0x80000000 + 0xFFFFFFFE + 1 = 0x7FFFFFFF` (`+2,147,483,647`), so `sum[31] = 0` (wrong sign due to two's-complement underflow!).
  - Overflow flag: `ovf = (a[31] ^ b[31]) & (a[31] ^ sum[31]) = (1 ^ 0) & (1 ^ 0) = 1`.
  - Corrected `slt` bit: `sum[31] ^ ovf = 0 ^ 1 = 1` $\rightarrow$ `result = 32'h00000001`, `zero = 0`.
- **Self-Check Understanding Questions:**
  1. *Why does `tb_alu` use `!==` instead of `!=` when comparing `result` against `exp_result`?* (With `!=`, an `x` or `z` output evaluates to `1'bx`, which Verilog treats as false in an `if`, silently masking uninitialized/floating bugs!)
  2. *Why must `imem.v` NOT have a `for` loop zeroing `RAM` before `$readmemh`?* (Quartus synthesis can prioritize the zero-initialization loop over `$readmemh`, synthesizing an all-zero NOP ROM.)

### Checkpoint CP2 — Experiment 2: The Controller
- **Changed Files:** `lab8/rtl/controller.v` (plus `maindec.v` and `aludec.v`).
- **Verification:** `tb_controller` **PASS** (`11 rows, 0 errors -> PASS`), matching Tables 8, 9, and 10.
- **Bit-by-Bit Walkthrough of `lw = 9'b101001000`:**
  `{regwrite=1, regdst=0 (rt), alusrc=1 (SignImm), branch=0, memwrite=0, memtoreg=1 (ReadData), jump=0, aluop=2'b00 (add)}`.
- **Self-Check Understanding Questions:**
  1. *Why can `RegDst` be `X` (`0`) for `sw` even though `rt` is used by `sw`?* (Because `sw` reads `R[rt]` via `ra2`/`rd2` (`writedata`) and has `RegWrite = 0`, so `wrmux` output `writereg` is never written!)
  2. *Why does `maindec` assign `9'bxxxxxxxxx` in `default` instead of `9'b000000000`?* (So illegal opcodes like `bne` on the base CPU immediately turn red `x` in simulation and fail loudly rather than masquerading as silent NOPs.)

### Checkpoint CP3 — Experiment 3: Datapath Built Step by Step
- **Changed Files:** `lab8/rtl/datapath.v`.
- **Verification:**
  - Step A (`tb_fetch`): 10 cycles match Table 12 (`PC = 0, 0, 0, 4, 8, c, 10, 14, 18, 1c`).
  - Step B (`tb_top -GPROG="prog_b_alu"`): `11 instructions checked, 0 errors -> PASS`.
  - Step C (`tb_top -GPROG="prog_c_mem"`): `11 instructions checked, 0 errors -> PASS`.
  - Step D (`tb_top -GPROG="prog_d_branch"`): `46 instructions checked, 0 errors -> PASS`.
- **Self-Check Understanding Questions:**
  1. *Why is `rf.we3` driven by `regwrite & en` instead of `regwrite` alone?* (When `en = 0` on the board, the processor is paused between single steps; gating `we3` with `en` keeps register state frozen until the single-cycle `en` pulse.)
  2. *Why does `pcmux` concatenate `pcplus4[31:28]` instead of `pc[31:28]`?* (The MIPS architecture defines `j` pseudo-direct addressing relative to the 256 MB region of `PC + 4`.)

### Checkpoint CP4 — Experiment 4: Complete Processor
- **Verified Files:** `lab8/rtl/mips.v`, `lab8/rtl/top.v`.
- **Verification:**
  - `tb_top_manual`: 16 lines match Table 18 and print `Wrote 7 to address 84 - compare with the expected value 7`.
  - `tb_top -GPROG="memfile"`: `16 instructions checked, 0 errors -> PASS` (`$2=7, $3=0xc, $4=1, $5=0xb, $7=7`).
  - `tb_top -GPROG="fib"`: `119 instructions checked, 0 errors -> PASS` (`$s0 = $16 = 0x000003db = 987`).
- **Self-Check Understanding Questions:**
  1. *Why are `writedata` values `xxxxxxxx` during Cycles 0–2 of `memfile.asm`, and why is that harmless?* (`addi` reads `instr[20:16]` (`rt`) on `ra2` even though `rt` is its destination register; since `$2`, `$3`, `$7` haven't been written yet, `rd2 = writedata = x`, which is harmless because `alusrc = 1` selects `signimm` and `memwrite = 0`.)
  2. *Why does `tb_top` check signals at `negedge clk` instead of `posedge clk`?* (At `posedge clk`, `pc` has just updated and combinational paths (`imem -> regfile -> alu -> dmem -> resmux`) settle; at `negedge clk` (5 ns into the 10 ns period), all combinational signals for the current instruction are stable right before the next `posedge clk` commits writes.)

### Checkpoint CP5 — Experiment 5: DE2-115 FPGA Top-Level & Quartus Compilation
- **Changed / Added Files:** `lab8/board/lab8_top.v`, `quartus/create_project.tcl`.
- **Verification:** `tb_lab8_top` **PASS** (`0 errors -> PASS`); Quartus Prime Lite 24.1 full compilation + TimeQuest timing analysis verified (`Fmax > 50 MHz` on Slow 1200mV 85C model, 0 inferred latches, 0 RTL truncation warnings).

### Checkpoint CP6 — Experiment 6: Extending ISA with `bne` and `ori`
- **Changed / Added Files:** `lab8/exp6/maindec.v`, `lab8/exp6/aludec.v`, `lab8/exp6/controller.v`, `lab8/exp6/immext.v`, `quartus/exp6_board/create_project_exp6.tcl`.
- **Verification:**
  - `tb_controller_x`: `11 rows, 0 errors -> PASS`.
  - `tb_top` (`work_exp6`) on `test_ext` (`22 instructions -> PASS`), `lab6_prog1` (`11 instructions -> PASS`), `lab6_prog2` (`9 instructions -> PASS`), `memfile` regression (`16 instructions -> PASS`).
  - `tb_lab8_top_exp6`: verifies `PROG0 = memfile.dat` (`PASS LED = 1`, word 21 = `0x00000007`) and `PROG1 = test_ext.dat` (`halted LED = 1`, `$t0 = 0x00008001`, word 21 = `0x0000000F`, word 22 = `0x000080F1`).
  - Base `rtl/` CPU with `lab6_prog1`: fails at Cycle 7 (`pc = 0x0000001c`, `bne`) with `x` control signals as expected.

### Bonus Checkpoints — Bonus 1 (`andi`, `slti`) & Bonus 3 (`jal`, `jr`)
- **Added Files:** `lab8/bonus/{maindec,aludec,controller,datapath,mips,tb_controller_bonus,tb_lab8_top_exp6}.v`, `lab8/prog/{bonus1_andi_slti,bonus3_jal_jr}.asm` (+ generated `.dat`, `.lst`, `_trace.tv`, `_final.txt`).
- **Verification:** `tb_controller_bonus` (`18 rows, 0 errors -> PASS`), `bonus1_andi_slti` (`16 instructions, 0 errors -> PASS`), `bonus3_jal_jr` (`101 instructions, 0 errors -> PASS`, nested `jal`/`jr` subroutines with stack frame saving `$ra` and `$s0`), plus 100% regression pass across all 8 starter programs!
