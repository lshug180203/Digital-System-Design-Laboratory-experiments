# Deliverables & Technical Verification Checklist

**Project:** Design of a Pipelined MIPS Processor on a Terasic DE2-115 FPGA Kit (Lab 7)  
**Target Device:** Intel Cyclone IV E `EP4CE115F29C7` (Terasic DE2-115)  
**Toolchain:** Intel Quartus Prime 24.1std.0 Build 1077 SC Lite Edition; Icarus Verilog (`iverilog`/`vvp`); Python 3.14.7

## 1. Generated Deliverables
- **Word Report (`.docx`):** `c:\Users\ADMIN\Documents\DSD_backup\lab7\DSD_Lab7_Pipelined_MIPS_DE2_115_Report.docx`
- **PDF Report (`.pdf`):** `c:\Users\ADMIN\Documents\DSD_backup\lab7\DSD_Lab7_Pipelined_MIPS_DE2_115_Report.pdf`
- **DE2-115 FPGA Project (`fpga/de2_115/`):** `top_de2_115.v`, `de2_115.qpf`, `de2_115.qsf`, `de2_115.sdc`, `mipstest.hex`, `DE2_115_pin_assignments.csv`, `tb_top_de2_115.v`
- **Quartus Reports (`fpga/de2_115/output_files/`):** `de2_115.map.rpt`, `de2_115.fit.rpt`, `de2_115.fit.summary`, `de2_115.sta.rpt`, `de2_115.sta.summary`, `de2_115.pin`

## 2. List of Figures
- **Figure 1:** MIPS 32-bit instruction encoding formats (R-type, I-type, and J-type). Source: Lab 7 Manual, Fig. A.1.
- **Figure 2:** Comparison of single-cycle, multicycle, and five-stage pipelined execution timing. Source: Lab 7 Manual, Fig. I.3.
- **Figure 3:** Six instructions executing concurrently in the five-stage MIPS pipeline. Source: Lab 7 Manual, Fig. I.1.
- **Figure 4:** Read-after-write (RAW) data hazard distances in the five-stage MIPS pipeline. Source: Lab 7 Manual, Fig. I.5.
- **Figure 5:** Control hazard penalty comparison: deciding branches in Memory (3-cycle flush) versus Decode (1-cycle flush). Source: Lab 7 Manual, Fig. I.6.
- **Figure 6:** Overall five-stage pipelined MIPS processor system architecture derived from src/top.v and src/mips.v.
- **Figure 7:** Complete pipelined MIPS processor schematic (Harris and Harris, Fig. 7.58, extended with addi and j). Source: Lab 7 Manual, Fig. B.1.
- **Figure 8:** Pipeline register module behaviors and exact datapath/control bit allocations (src/flopr*.v, datapath.v, controller.v).
- **Figure 9:** 32-bit ALU internal block diagram matching src/alu.v (overflow-safe signed SLT).
- **Figure 10:** Pipelined control unit block diagram (src/controller.v, maindec.v, and aludec.v).
- **Figure 11:** Dual-level data forwarding architecture for Execute ALU inputs and Decode branch comparator.
- **Figure 12:** Hazard detection, stall, bubble-injection, and flush control architecture (src/hazard.v).
- **Figure 13:** Cycle-accurate pipeline stall, bubble, forwarding, and flush timing diagram for mipstest.asm (cycles 6–14).
- **Figure 14:** Questa 2024.3 waveform — Lab 5 Fetch stage (tb_lab05_fetch, cycles 1–14): sequential PCF, imem_addr PCF[7:2], InstrF, PCPlus4F, and errors = 0.
- **Figure 15:** Questa 2024.3 waveform — Lab 6 Decode stage (tb_lab06_decode, cycles 1–14): InstrD lagging InstrF by 1 cycle, decoded rsD/rtD/rdD, RD1D/RD2D, SignImmD (including -20 → 0xffffffec), and errors = 0.
- **Figure 16:** Questa 2024.3 waveform — Lab 7 Execute stage (tb_lab07_execute, cycles 1–14): RD1E, RD2E, SrcBE, ALUOutE, ZeroE, WriteRegE, Execute control signals, and errors = 0.
- **Figure 17:** Questa 2024.3 waveform — Lab 8 Memory & Writeback stages (nohazard.asm, cycles 1–33): MemWriteM pulses at stores, ReadDataM load, 4-cycle ResultW writeback latency, and RegWriteW/WriteRegW.
- **Figure 18:** Questa 2024.3 waveform — Lab 1 Pipeline Registers (tb_flops, 0–62 ns, cursor at 35.501 ns): reset, load (AA), stall hold (AA), flush clear (00), stall+clear priority (flopenrc holds 3C while floprc clears to 00), async reset, and errors = 0.
- **Figure 19:** Questa 2024.3 waveform — Lab 3 32-Bit ALU (tb_alu, vectors 0–20): directed cases including 2+3=5, 5−5=0 (zero=1), −10<2=1, signed-overflow SLT cases (0x7fffffff < 0x80000000 = 0 and 0x80000000 < 0x7fffffff = 1 with overflow v=1), AND/OR, random checks, and errors = 0.
- **Figure 20:** Questa 2024.3 waveform — Lab 3 Register File (tb_regfile): sequential writes to $0–$31, combinational dual-port readback (hard-wired $0 = 0), falling-edge write of 32'hcafef00d to $9 observable on rd1, and errors = 0.
- **Figure 21:** Questa 2024.3 waveform — Lab 9 Data Forwarding (forward.asm, cycles 1–26): ForwardAE/ForwardBE switching between 10 (MEM), 01 (WB), and 00 (regfile) with MEM priority on back-to-back writes to $6 and $0 suppression.
- **Figure 22:** Questa 2024.3 waveform — Lab 10 Load-Use Hazard Stall (loaduse.asm, cycles 1–35): MemtoRegE=1 matching rsD/rtD drives lwstall=StallF=StallD=FlushE=1 for one cycle (visible at cycles 8, 14, and 20–21), followed by WB→EX forwarding.
- **Figure 23:** Questa 2024.3 waveform — Lab 11 Branch & Jump Handling (t3_branch.asm, cycles 1–54): BranchD, JumpD, EqualD, PCSrcD, PCBranchD/PCJumpD, ForwardAD/ForwardBD, branchstall, StallF/StallD, FlushE, and single-cycle FlushD pulses.
- **Figure 24:** Questa 2024.3 waveform — Lab 11 Directed Hazard Unit Verification (tb_hazard): FAE/FBE (MEM priority & $0 suppression), FAD/FBD, lwstall, branchstall (EX ALU & MEM load), FlushE, FlushD (taken branch & jump), and errors = 0.
- **Figure 25:** Questa 2024.3 waveform — Lab 11 Complete Pipelined MIPS Processor (mipstest.asm, cycles 1–32): PCF, InstrF, InstrD, shadow InstrE/M/W, SrcAE/SrcBE, ALUOutE, ALUOutM, WriteDataM, MemWriteM, ReadDataM, ResultW, RegWriteW, WriteRegW, ForwardAE/BE/AD/BD, StallF/D, FlushD/E, PCSrcD, BranchD, JumpD, and EqualD.
- **Figure 26:** Register file waveform (tb_regfile): falling-edge write at 365 ns becomes readable immediately on rd1. Source: Lab 7 Manual, Fig. 3.1.
- **Figure 27:** Lab 10 load-use stall waveform (loaduse.asm): lw in EX triggers StallF=StallD=FlushE=1 for one cycle. Source: Lab 7 Manual, Fig. 10.3.
- **Figure 28:** Lab 11 branch stall, ForwardAD forwarding, and taken-branch FlushD waveform (mipstest.asm, cycles 6–13). Source: Lab 7 Manual, Fig. 11.5.
- **Figure 29:** DE2-115 board-wrapper simulation signals parsed directly from newly executed tb_top_de2_115 run (26 KEY[1] presses).
- **Figure 30:** Terasic DE2-115 FPGA implementation architecture (top_de2_115.v reusing unmodified cpu_board.v).
- **Figure 31:** Questa 2024.3 waveform — Lab 13 Terasic DE2-115 Board Wrapper (tb_top_de2_115): Test 1 single-step (26 presses, done=1 at press 23, value=32'h00000007) and Test 2 auto-run mode (SW=18'h20095, HEX0=7'b1111000 displaying 7).
- **Figure 32:** Physical DE2-115 test — Step 0 (Reset state, rotated upright): HEX7..HEX0 = 00000000, all LEDR and LEDG indicators OFF (SW[17:0] = 0).
- **Figure 33:** Physical DE2-115 test — Step 7 (beq $5,$7,end branch stall): HEX7..HEX0 = 0000001C; LEDR[7,5,4,1,0] illuminated matching FwdD=1, FBE=01, FAE=10, FlushE=1, StallD=1.
- **Figure 34:** Physical DE2-115 test — Step 10 (beq $4,$0,around branch stall, SW[17]=1): HEX7..HEX0 = 00000024; LEDR[17,1,0] (run, FlushE, StallD) and LEDG[1] illuminated.
- **Figure 35:** Physical DE2-115 test — Step 18 (j end with sw $7,68($3)): HEX7..HEX0 = 00000040; LEDR[8] (MemWriteM=1, Mem[80]←7) and LEDR[2] (FlushD=1) illuminated.
- **Figure 36:** Physical DE2-115 test — Step 21 (j done first entry): HEX7..HEX0 = 0000004C; LEDR[2] (FlushD=1) illuminated and LEDG[8] (done) still OFF before Step 22 store.
- **Figure 37:** Physical DE2-115 test — Step 22 (sw $2,84($0)): HEX7..HEX0 = 00000048; LEDR[8] (MemWriteM=1) illuminated as final result 7 is written to Mem[84].
- **Figure 38:** Physical DE2-115 test — Auto-run debug capture (SW[17]=1, sel=100 Mem[addr*4]): HEX7..HEX0 = 357CFFC5 with LEDR[17,16,15,2] and LEDG[7,1,0] illuminated. Final Mem[84]=00000007 and LEDG[8]=1 photo still pending.
- **Figure 39:** Pipeline register waveform (tb_flops, Lab 1). Source: Lab 7 Manual, Fig. 1.2.
- **Figure 40:** Pipelined control unit waveform (tb_controller, Lab 4). Source: Lab 7 Manual, Fig. 4.1.
- **Figure 41:** EX-stage forwarding waveform (forward.asm, Lab 9). Source: Lab 7 Manual, Fig. 9.3.
- **Figure 42:** lw, jump in Decode, and final store of 7 to address 84 (mipstest.asm, cycles 16–23). Source: Lab 7 Manual, Fig. 11.6.

## 3. List of Tables
- **Table 1:** List of technical abbreviations used in this report.
- **Table 2:** Summary of functional, verification, and FPGA platform design requirements.
- **Table 3:** Supported ten-instruction MIPS subset plus NOP encoding.
- **Table 4:** Pipeline register instances and exact bit widths in the final processor.
- **Table 5:** Main and ALU decoder truth table matching src/maindec.v and src/aludec.v.
- **Table 6:** Pipeline register verification results from tb_flops (newly executed and matching logs/lab01.log).
- **Table 7:** Complete Lab 11 processor regression verification results (note * below).
- **Table 8:** Lab 12 fault-injection detection matrix (newly executed, exact match to logs/lab12_faults.log).
- **Table 9:** Side-by-side comparison of supplied reference logs and newly executed simulations.
- **Table 10:** Questa 2024.3 vlog compilation verification and embedded Wave GUI screenshot status across all 13 scripts.
- **Table 11:** Verified hierarchical signal paths used in sim_lab11_mipstest.do and sim_lab13_de2_115.do.
- **Table 12:** Comparison of FPGA platforms and explicit rejection of the incompatible DE2 Cyclone II pin CSV.
- **Table 13:** Terasic DE2-115 clock, push-button, and slide-switch assignments.
- **Table 14:** Debug display multiplexer select table (cpu_board.v).
- **Table 15:** Red and green LED status indicator mapping in top_de2_115.v.
- **Table 16:** Measured Quartus Prime 24.1std.0 Fitter resource utilization on Terasic DE2-115 (EP4CE115F29C7).
- **Table 17:** Measured Static Timing Analysis results for CLOCK_50 (50 MHz, 20.000 ns period) from de2_115.sta.rpt.
- **Table 18:** Summary of all significant Quartus synthesis, fitter, and STA warnings.
- **Table 19:** Physical Terasic DE2-115 board test observations compared against tb_top_de2_115 simulation.
- **Table 20:** Summary of project objective achievement status.
- **Table 21:** Complete verified 106-pin assignment table for top_de2_115 (from DE2_115_pin_assignments.csv).
- **Table 22:** Technical verification checklist and pending student hardware evidence.

## 4. Technical Verification Summary
| Item | Status | Notes |
|---|---|---|
| Labs 1–13 RTL simulations (Icarus Verilog) | PASS (exact match) | All 13 logs match supplied `logs/` byte-for-byte excluding benign `$readmemh` warnings. |
| Lab 12 Fault Injection (F1–F9) | PASS (9/9 caught) | Executed on temporary copies in `sim/fault/`; `src/` untouched. |
| Lab 12 Verilator Lint | OMITTED | Verilator not installed on this machine; Quartus Analysis & Synthesis completed instead. |
| DE2-115 Pin Verification | PASS (106/106) | Official DE2-115 CSV; 0 conflicts; Bank 4/5 split on `HEX3` respected; Cyclone II CSV rejected. |
| `tb_top_de2_115` Board Wrapper Sim | PASS | Single-step (26 presses, `done=1`, `Mem[84]=7`) + Auto-run (`721` board clocks). |
| Quartus Analysis & Synthesis | PASS | `0` errors, `0` critical warnings (`23.18 s`). |
| Quartus Fitter (`EP4CE115F29C7`) | PASS | `0` errors, `5` warnings, `3,577 / 114,480` LEs (3%), `2,513` regs (2%), `3` M9Ks, `106` pins. |
| Quartus Static Timing Analysis | PASS (with note) | `Fmax = 237.14 MHz` on `CLOCK_50` (Slow 1200 mV 85 °C, slack `+15.783 ns`); `1` unconstrained generated clock (`SW[17]`). |
| Questa 2024.3 `vlog` Compile (13 `.do` scripts) | PASS (13/13) | `0` errors, `0` warnings across all 11 waveform groups; logs in `results/modelsim/compile_logs/`. |
| Questa 2024.3 `vsim` & GUI Wave Screenshots | DONE (13/13) | License rehosted (`LR-223164_License.dat`); all 13 real Wave PNGs embedded in Chapters 4–6 & archived in `results/modelsim/waveforms/`. |
| Physical DE2-115 Board Testing | PARTIAL (7 photos) | Steps 0, 7, 10, 18, 21, 22 physically verified on `EP4CE115F29C7N` (Sec. 6.12.1); auto-run `sel=100` photo shows `357CFFC5`. |
| Original Files Preserved | PASS | No original file in `src/`, `steps/`, `tb/`, `prog/`, `logs/`, or DE10-Lite/Basys 3 modified. |

## 5. Missing Information / Physical Hardware Evidence Required from Student
1. **Cover Page Metadata:** Replace `[TO BE COMPLETED BY STUDENT]` placeholders for Student Name, Student ID, and Instructor.
2. **Bitstream Generation (`.sof`):** Open `fpga/de2_115/de2_115.qpf` in Quartus Prime 24.1std.0 Lite and run **Processing → Start → Start Assembler** to generate `output_files/de2_115.sof`.
3. **Physical DE2-115 Programming & Photographs:** Program the physical Terasic DE2-115 via USB-Blaster (with instructor/user permission) and capture clear photographs showing:
   - Reset state (`KEY[0]` released, `HEX7..HEX0 = 00000000`, `LEDG[8] = 0`).
   - A stall/flush step (e.g., step 7: `LEDR[0]=1, LEDR[1]=1`; step 11: `LEDR[2]=1`).
   - Final completed state after 26 presses (`LEDG[8] = 1`, `SW[7:5]=100, SW[4:0]=10101` showing `Mem[84] = 00000007`).
   - Auto-run mode (`SW[17] = 1`) running to completion (`cycles = 0000001A`).
4. **On-Board Regfile Read-During-Write Check:** Confirm that `R[2]..R[7]` match `{7, C, 1, B, 0, 7}` on physical silicon (specifically checking for any impact of Quartus Warning 276027 on inferred dual-clock M9K RAM in `regfile_dbg`).
5. **Completed Table 13.3 Hardware Sign-Off:** Record observed `HEX7..HEX0` and `LEDR`/`LEDG` values for presses 0–25 and attach instructor demonstration signature.
