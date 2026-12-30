# Multicycle MIPS Microprocessor Architecture (Baseline + Lab 12 BNE Extension)

## 1. Architectural Overview
The implemented processor is a 32-bit **Multicycle MIPS Microprocessor** targeting the Terasic DE2-115 FPGA (`EP4CE115F29C7`). Every instruction executes over 3 to 5 clock cycles so that a single unified 64×32-bit memory (`mem.v`) and a single 32-bit ALU (`alu.v`) are time-multiplexed across instruction fetch, decode/branch-target calculation, execution/address generation, memory access, and register writeback.

## 2. Supported Instruction Set (11 Instructions)

| Instruction | Format | Opcode (`31:26`) | Funct (`5:0`) | Operation | FSM Sequence | Cycles |
|---|---|---|---|---|---|---|
| `add rd, rs, rt` | R | `000000` | `100000` | `R[rd] <- R[rs] + R[rt]` | S0→S1→S6→S7 | 4 |
| `sub rd, rs, rt` | R | `000000` | `100010` | `R[rd] <- R[rs] - R[rt]` | S0→S1→S6→S7 | 4 |
| `and rd, rs, rt` | R | `000000` | `100100` | `R[rd] <- R[rs] & R[rt]` | S0→S1→S6→S7 | 4 |
| `or rd, rs, rt` | R | `000000` | `100101` | `R[rd] <- R[rs] \| R[rt]` | S0→S1→S6→S7 | 4 |
| `slt rd, rs, rt` | R | `000000` | `101010` | `R[rd] <- (R[rs] < R[rt])` signed | S0→S1→S6→S7 | 4 |
| `addi rt, rs, imm` | I | `001000` | — | `R[rt] <- R[rs] + SignImm` | S0→S1→S9→S10 | 4 |
| `lw rt, imm(rs)` | I | `100011` | — | `R[rt] <- Mem[R[rs] + SignImm]` | S0→S1→S2→S3→S4 | 5 |
| `sw rt, imm(rs)` | I | `101011` | — | `Mem[R[rs] + SignImm] <- R[rt]` | S0→S1→S2→S5 | 4 |
| `beq rs, rt, label` | I | `000100` | — | `if (R[rs]==R[rt]) PC <- BTA` | S0→S1→S8 | 3 |
| `j label` | J | `000010` | — | `PC <- {PC[31:28], addr, 2'b00}` | S0→S1→S11 | 3 |
| **`bne rs, rt, label`** *(Lab 12)* | I | `000101` | — | `if (R[rs]!=R[rt]) PC <- BTA` | S0→S1→S12 | 3 |

## 3. Datapath Microarchitecture
- **Architectural state:** `PC` (`flopenr`, enabled by `PCEn`), 32×32-bit `regfile` (`$0` hardwired to `0`, combinational 2R, synchronous 1W), 64×32-bit unified `mem` (word-indexed via `a[7:2]`).
- **Non-architectural registers:** `IR` (`flopenr`, enabled by `IRWrite`), `Data` (`flopr`), `A` (`flopr`), `B`/`writedata` (`flopr`), `ALUOut` (`flopr`).
- **Multiplexers:** `adrmux` (`IorD`), `regdstmux` (`RegDst`), `wdmux` (`MemtoReg`), `srcamux` (`ALUSrcA`), `srcbmux` (`ALUSrcB`), `pcmux` (`PCSrc`).
- **Overflow-correct ALU:** `bb = alucontrol[2] ? ~b : b`; `sum = a + bb + alucontrol[2]`; `ovf = (a[31]^b[31]) & (a[31]^sum[31])`; `SLT = {31'b0, sum[31] ^ ovf}`; `zero = (result == 32'b0)`.
- **PC-enable logic (Lab 12 extended):**
  ```verilog
  assign pcen = pcwrite | (branch & zero) | (bne & ~zero);
  ```

## 4. Extended 13-State Moore FSM (State-Output Table)

Control word (16 bits): `{PCWrite, MemWrite, IRWrite, RegWrite, ALUSrcA, Branch, BNE, IorD, MemtoReg, RegDst, ALUSrcB[1:0], PCSrc[1:0], ALUOp[1:0]}`

| State | Code | PCWr | MemWr | IRWr | RegWr | SrcA | Br | BNE | IorD | M2R | RDst | SrcB | PCSrc | ALUOp | Next State(s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S0 Fetch | `0000` | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `01` | `00` | `00` | S1 |
| S1 Decode | `0001` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `11` | `00` | `00` | S2/S6/S8/S9/S11/S12 |
| S2 MemAdr | `0010` | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | `10` | `00` | `00` | S3 (`lw`) / S5 (`sw`) |
| S3 MemRead | `0011` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | `00` | `00` | `00` | S4 |
| S4 MemWB | `0100` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | `00` | `00` | `00` | S0 |
| S5 MemWrite | `0101` | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | `00` | `00` | `00` | S0 |
| S6 Execute | `0110` | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | `00` | `00` | `10` | S7 |
| S7 ALUWB | `0111` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | `00` | `00` | `00` | S0 |
| S8 Branch | `1000` | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | `00` | `01` | `01` | S0 |
| S9 ADDIEx | `1001` | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | `10` | `00` | `00` | S10 |
| S10 ADDIWB | `1010` | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | `00` | `00` | `00` | S0 |
| S11 Jump | `1011` | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `00` | `10` | `00` | S0 |
| **S12 BNEEX** | `1100` | 0 | 0 | 0 | 0 | 1 | 0 | **1** | 0 | 0 | 0 | `00` | `01` | `01` | S0 |

## 5. Lab 12 Extension Selection Justification
Among the five candidate extensions (`ori`, `bne`, `jal`, `jr`, `lui`), **`bne`** was chosen because:
1. It completes MIPS conditional branch support, enabling backward countdown loops without extra `beq + j` overhead.
2. It adds **zero 32-bit multiplexers** to the datapath, preserving critical-path timing and requiring only +14 LEs (+0.28%) and +0 flip-flops on Cyclone IV E `EP4CE115F29C7`.
3. It reuses `ALU` subtraction (`ALUOp=01`), `Zero`, speculative `BTA` in `ALUOut`, and `PCSrc=01`, while preserving 100% backward compatibility with all 10 baseline instructions and existing datapath interfaces.
4. It enables rigorous verification of forward taken, backward loop, and loop-exit not-taken control flow, raising full FSM coverage to **13/13 states and 19/19 transitions**.
