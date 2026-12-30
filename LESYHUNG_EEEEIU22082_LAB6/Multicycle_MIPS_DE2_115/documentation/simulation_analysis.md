# QuestaSim Simulation & Waveform Analysis

All 18 waveforms below were generated natively by **Questa Intel Starter FPGA Edition-64 `vsim` 2024.3** (`2024.09 Sep 10 2024`), archived as `.wlf` databases, reusable `.do` configurations, and individual per-waveform explanation files (`*_explanation.md`) in `simulation/questa/waveforms/`, and captured as genuine full-width GUI screenshots in `simulation/questa/screenshots/`.

## Waveform Catalog and Technical Explanations

| ID | Lab | Screenshot & Explanation File | DUT / WLF | Key Verified Behavior & Cursor Checkpoints |
|---|---|---|---|---|
| **WF01** | 1–2 | `WF01_building_blocks.png` / `WF01_building_blocks_explanation.md` | `flopenr`, `mux4`, `signext`, `sl2` (`tb_building_blocks_wave.wlf`) | `flopenr` load (`16 ns`), `en=0` hold (`26 ns`), reload (`46 ns`), async reset (`53 ns`); `mux4` `sel=00..11`; `signext`/`sl2` positive & negative immediates |
| **WF02a** | 3 | `WF02a_alu_overflow_slt.png` / `WF02a_alu_overflow_slt_explanation.md` | `alu` (`tb_alu.wlf`, 20 vectors) | All 5 ALU ops match `exp_result`; cursors `14 ns` (`#14`: `80000000<7fffffff`) & `16 ns` (`#16`: `80000000<00000001`) confirm `ovf=1 -> result=1` |
| **WF02b** | 3 | `WF02b_aludec.png` / `WF02b_aludec_explanation.md` | `aludec` (`tb_aludec.wlf`) | All 7 truth-table rows (`ALUOp=00->010` at `0 ns`, `01->110` at `1 ns`, `10` + `funct` for `add/sub/and/or/slt`, active cursor `6 ns`) |
| **WF03** | 4 | `WF03_regfile.png` / `WF03_regfile_explanation.md` | `regfile` (`tb_regfile.wlf`) | Sync writes `$1..$31` (`315 ns`), `$0=0` protection, dual-port readback (`326 ns`), `we3=0` hold on `$5=05050505` (`356 ns`) |
| **WF04** | 5 | `WF04_unified_memory.png` / `WF04_unified_memory_explanation.md` | `mem` (`tb_mem.wlf`) | Program words `0..3` intact (`2 ns`), data words `20..29` sync write (`50 ns`) & async readback (`100 ns`: `a=0x60 -> rd=a0000018`) |
| **WF05** | 6 | `WF05_fetch_datapath.png` / `WF05_fetch_datapath_explanation.md` | `dp_fetch` (`tb_dp_fetch.wlf`) | Simultaneous `IR <- Mem[PC]` and `PC <- PC+4` on FETCH (`15, 35, 55 ns`); HOLD on `pcen=0, irwrite=0` (`25 ns`) |
| **WF09** | 7 | `WF09_dp_rtype_lab7.png` / `WF09_dp_rtype_lab7_explanation.md` | `dp_rtype` (`tb_dp_rtype.wlf`) | R-type `S0->S1->S6->S7` execution writing `ALUOut` to `$4=7, $5=4, $5=0xB, $6=0` |
| **WF10a** | 8a | `WF10a_dp_mem_lw_sw_lab8a.png` / `WF10a_dp_mem_lw_sw_lab8a_explanation.md` | `dp_mem` (`tb_dp_mem.wlf`) | `sw` (`118 ns`, S5: `iord=1, adr=0x50, wd=0x0c`) and `lw` (`198 ns` S3 read -> `208 ns` S4 writeback `$4=0x0c`) |
| **WF10b** | 8b | `WF10b_dp_full_beq_lab8b.png` / `WF10b_dp_full_beq_lab8b_explanation.md` | `datapath` (`tb_dp_full.wlf`) | `beq` not-taken (`268 ns`, `z=0, pcen=0`) vs. `beq` taken (`338 ns`, `z=1, pcen=1 -> pcnext=0x28`) |
| **WF10c** | 8b | `WF10c_dp_full_jump_lab8b.png` / `WF10c_dp_full_jump_lab8b_explanation.md` | `datapath` (`tb_dp_full.wlf`) | `j end` (`578 ns`, S11: `pcen=1, pcnext=0x44`) jumping directly to final `sw` (`618 ns`, `adr=0x54, wd=7`) |
| **WF06a** | 9, 12 | `WF06a_controller_fsm.png` / `WF06a_controller_fsm_explanation.md` | `maindec` (`tb_maindec.wlf`) | All 7 opcode paths: `lw` (`60 ns` S4), `sw`, R-type, `beq` (`170 ns` S8), `addi`, `j`, and Lab 12 `bne` (`270 ns` S12: `bne=1, pcsrc=01, aluop=01`) |
| **WF06b** | 9, 12 | `WF06b_controller_pcen.png` / `WF06b_controller_pcen_explanation.md` | `controller` (`tb_controller.wlf`) | `pcen = pcwrite \| (branch & zero) \| (bne & ~zero)` and `alucontrol` across `beq` (`40/41 ns`), R-type `sub`, and `bne` (`108 ns` `z=0->pcen=1`, `110–111 ns` `z=1->pcen=0`) |
| **WF07a** | 10 | `WF07a_processor_full.png` / `WF07a_processor_full_explanation.md` | `top` (`tb_top_manual.wlf`) | Full 16-instruction, 62-cycle execution (`CPI=3.875`) from reset (`22 ns`) to `Mem[84]=7` (`630 ns`) |
| **WF07c** | 10 | `WF07c_processor_first_and_branch.png` / `WF07c_processor_first_and_branch_explanation.md` | `top` (`tb_top_manual.wlf`) | Full-processor `beq` not-taken (`285 ns`, `z=0, pcen=0`) vs. taken (`355 ns`, `z=1, pcen=1 -> 0x28`) |
| **WF07b** | 10 | `WF07b_processor_lw_j_sw.png` / `WF07b_processor_lw_j_sw_explanation.md` | `top` (`tb_top_manual.wlf`) | Final sequence: `lw $2,80($0)` (`565 ns`, `$2=7`), `j end` (`595 ns`, `PC=0x44`), `sw $2,84($0)` (`630 ns`, `adr=0x54, wd=7`) |
| **WF08a** | 11 | `WF08a_fpga_step_mode.png` / `WF08a_fpga_step_mode_explanation.md` | `cpu_board` (`tb_cpu_board.wlf`) | STEP mode (`run=0`): 4 debounced presses step `addi $2,$0,5` through `S0->S1->S9->S10->S0` (`PC=4, IR=20020005, cyc=4`) |
| **WF08b** | 11 | `WF08b_fpga_run_mode_done.png` / `WF08b_fpga_run_mode_done_explanation.md` | `cpu_board` (`tb_cpu_board.wlf`) | RUN mode (`run=1`): `sw Mem[84]=7` (`5780 ns`, `mw=1`) latches `done=1` at cycle `62` (`5820 ns`, `0x3e`) |
| **WF11** | 12 | `WF11_lab12_bne_extension.png` / `WF11_lab12_bne_extension_explanation.md` | Extended `top` (`tb_top_bne.wlf`) | Forward taken `bne` (`165 ns`), 3× backward loop `bne` (`275 ns`, `$3` accumulates `4+3+2+1=10`), and not-taken exit (`605 ns`, `z=1, pcen=0`) |
