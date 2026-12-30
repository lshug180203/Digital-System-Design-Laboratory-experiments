# Implementation Notes & Change Log

## 1. Preservation of Original RTL
All 19 base RTL modules in `src/`, all 10 intermediate modules in `steps/`, all 4 Lab 18 extension modules in `ext/`, and all original FPGA core/debug modules (`fpga/cpu_board.v`, `fpga/riscv_dbg.v`, `fpga/datapath_dbg.v`, `fpga/regfile_dbg.v`, `fpga/dmem_dbg.v`, `fpga/imem_rom.v`, `fpga/debounce.v`, `fpga/hex7seg.v`, `fpga/lab_demos.v`) were audited and passed 100% of unit, partial-pipeline, directed, random, and board simulations **without requiring any RTL bug fixes**. The original `lab8/code/` directory remains untouched as a clean backup.

## 2. Additions and Portability Updates (Strictly Documented)
1. **Pure-Python RV32I Assembler Fallback (`tools/rv32asm.py` & `tools/asm.sh`):**
   - Because `riscv64-unknown-elf-as` is not installed on this Windows host, `tools/rv32asm.py` was written for the exact Lab 8 RV32I + Lab 18 (`bne`/`jalr`) instruction subset (supporting `x0`–`x31` and ABI register aliases).
   - Verified 21/21 words bit-for-bit identical against the supplied `tests/riscvtest.txt`, and verified all assembled test programs produce identical instruction counts, cycle counts, stalls, flushes, and event counts as the manual's Appendix A.
   - `tools/asm.sh` retains `riscv64-unknown-elf-as` as primary and falls back to `tools/rv32asm.py` when binutils are absent.
2. **Cross-Platform Regression Portability (`run_all.sh`, `tools/rand_test.py`, `tools/mutate.py`, `tools/run_all_win.py`):**
   - Updated `run_all.sh` and `tools/asm.sh` to auto-detect a working `python3` / `python` interpreter so `sh run_all.sh` runs cleanly on both Linux and Windows (Git Bash) without hitting Windows Store Python aliases.
   - Updated subprocess calls in `rand_test.py` and `mutate.py` to resolve `.CMD` shims via `shutil.which()` so Icarus Verilog 12.0 works cleanly on Windows without modifying test logic.
   - Added `tools/run_all_win.py` mirroring `run_all.sh` verbatim for native Windows PowerShell execution.
3. **ModelSim / Questa 2024.3 Simulation Environment (`modelsim/` & `results/modelsim/waveforms/`):**
   - Created `compile.do`, `simulate.do`, `wave.do`, `run_all.do` (all 22 testbenches including `tb_de2_115`), and 12 individual waveform scripts (`sim_pipeline_registers.do`, `sim_alu.do`, `sim_regfile_timing.do`, `sim_controller_pipeline.do`, `sim_fetch_stage.do`, `sim_decode_stage.do`, `sim_execute_stage.do`, `sim_memory_writeback.do`, `sim_forwarding.do`, `sim_load_use_stall.do`, `sim_branch_flush.do`, and `sim_complete_processor.do`) using verified RTL hierarchical signal paths, with corresponding `.do` files saved alongside waveforms in `results/modelsim/waveforms/`.
4. **Terasic DE2-115 FPGA Implementation (`fpga/de2_115/` & `tb/tb_de2_115.v`):**
   - Created `top_de2_115.v` wrapping the unmodified `cpu_board.v` (and `lab_demos.v` for `LAB0`–`LAB5` via command-line/macro selection with guarded default `LAB17`) for Cyclone IV E `EP4CE115F29C7` (50 MHz `CLOCK_50`, active-low `KEY[1:0]`, `SW[10:0]`, `LEDR[17:0]`, `LEDG[8:0]`, and 8 active-low 7-bit displays `HEX7..HEX0`).
   - Added `SW[10]` to switch cleanly between the manual's Table 17.1 layout (`SW[10]=0`) and full 32-bit `HEX7..HEX0` display (`SW[10]=1`).
   - Generated `de2_115.qsf` programmatically from the official Terasic `DE2_115_pin_assignments.csv` (106 pins verified, including `HEX3[0..1]` at `2.5 V` and `HEX3[2..6]` at `3.3-V LVTTL`), with `AUTO_RAM_RECOGNITION OFF` and `AUTO_SHIFT_REGISTER_RECOGNITION OFF` to keep `regfile_dbg` and `dmem_dbg` in deterministic logic flip-flops and eliminate Quartus `Warning (276027)` dual-clock M9K read-during-write hazards.
   - Authored `de2_115.sdc` constraining both `CLOCK_50` (20 ns) and the generated `cpu_clk` net (`board|cpu_clk|combout`, 40 ns) so Quartus Timing Analyzer evaluates the real silicon Fmax (`46.76 MHz` Slow 85 °C, 0 Timing Analyzer warnings) and critical path of the pipelined RISC-V core.
   - Added self-checking testbench `tb/tb_de2_115.v` verifying `top_de2_115` in both Icarus Verilog and Questa 2024.3.
