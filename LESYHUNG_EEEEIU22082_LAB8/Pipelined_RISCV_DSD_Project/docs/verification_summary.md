# Verification & Synthesis Summary — Pipelined RISC-V Processor (DSD Lab 8)

## 1. Icarus Verilog 12.0 Automated Regression (`sh run_all.sh` & `python tools/run_all_win.py`)
- **Result:** `=== summary: 26 PASS, 0 FAIL ===`
- **Unit Tests (Labs 1–6):** 9/9 PASS (`tb_flops`, `tb_mux`, `tb_extend`, `tb_alu` [2010 vectors], `tb_regfile`, `tb_mem`, `tb_decoders`, `tb_controller`, `tb_hazard`).
- **Partial Pipelines (Labs 7–11):** 5/5 PASS (`tb_step1` through `tb_step5`).
- **Steps 6–9 Matrix (Labs 12–15):** Exact expected staircase confirmed:
  - `step6`: passes `riscvtest_nops` only (fails all hazard programs).
  - `step7` (+forwarding): passes `riscvtest_nops`, `riscvtest_fwd`, `t1_forward`; fails load-use/branch tests.
  - `step8` (+stall): additionally passes `riscvtest_br`, `t2_lwstall`; fails branch-flush tests.
  - `step9 (top)`: passes ALL 7 programs (`riscvtest` 16 events last cycle 26, `t1_forward` 14 events, `t2_lwstall` 19 events, `t3_branch` 18 events) + textbook `testbench` (`Simulation succeeded (cycle 25)`).
- **Constrained-Random Verification (Lab 16):** `200 PASS, 0 FAIL | 11294 instructions, 13364 cycles, 206 stalls, 1064 flush bubbles, avg CPI 1.112`.
- **Mutation Analysis (Lab 16):**
  - Killed by unit tests: **15 / 18 (83.3%)** (unit-only survivors: M11, M13, M17).
  - Killed by system tests: **16 / 18 (88.9%)** (system-only survivors: M15, M16).
  - Combined unit + system mutation score: **18 / 18 (100.0%)**.
- **FPGA Wrapper & Demos (Lab 17):** `PASS tb_board`, `PASS tb_demos`, plus new `PASS tb_de2_115`.
- **Optional Extension `bne`/`jalr` (Lab 18):** 6/6 PASS (`ext_riscvtest`, `ext_t1_forward`, `ext_t2_lwstall`, `ext_t3_branch`, `ext_t4_bne` [25 events, last cycle 60], `ext_t5_call` [33 events, last cycle 71]).

## 2. Questa Intel Starter FPGA Edition 2024.3 (`modelsim/run_all.do`)
- **Compilation:** 0 Errors, 0 Warnings across `src/`, `steps/`, `fpga/`, `tb/` (including `tb_de2_115.v`).
- **Simulation:** 22/22 testbenches PASS, 0 Errors (`tb_flops`..`tb_hazard`, `tb_step1`..`tb_step5`, `tb_top` on `riscvtest`/`t1_forward`/`t2_lwstall`/`t3_branch`, `testbench`, `tb_board`, `tb_demos`, `tb_de2_115`).
- **Waveforms:** 12 genuine QuestaSim GUI waveform screenshots (`results/modelsim/waveforms/questa_gui/*.png`, embedded in `docs/Pipelined_RISCV_DSD_Lab_Report.docx`) plus 12 companion VCD-rendered plots (`results/modelsim/waveforms/*.png`), with corresponding `.do` scripts and `.vcd` dumps saved under `results/modelsim/waveforms/`.

## 3. Quartus Prime Lite 24.1std.0 Build 1077 (Terasic DE2-115, `EP4CE115F29C7`)
- **Flow Status:** Successful (exit code 0, 0 errors, **0 Timing Analyzer warnings**, `.sof` bitstream generated: `3,541,736 bytes`).
- **Determinism Fix:** `AUTO_RAM_RECOGNITION OFF` and `AUTO_SHIFT_REGISTER_RECOGNITION OFF` keep `regfile_dbg` (falling-edge write + combinational reads) and `dmem_dbg` in deterministic logic flip-flops, eliminating Quartus `Warning (276027)` (undefined dual-clock M9K read-during-write behavior) and guaranteeing exact silicon equivalence with RTL simulation.
- **Resource Utilization (Fitter Summary):**
  - Total Logic Elements: `5,737 / 114,480 (5%)`
  - Combinational Functions: `4,856 / 114,480 (4%)`
  - Dedicated Logic Registers: `3,687 / 114,480 (3%)`
  - Total Memory Bits: `0 / 3,981,312 (0%)`
  - Total Pins: `106 / 529 (20%)` (all 106 verified against official Terasic CSV)
  - Embedded Multipliers / PLLs: `0 / 532`, `0 / 4`
- **Static Timing Analysis (All 3 PVT Corners MET, TNS = 0.000 ns, 0 Warnings):**
  - Slow 1200mV 85C Fmax: `cpu_clk = 46.76 MHz`, `CLOCK_50 = 210.17 MHz`
  - Slow 1200mV 0C Fmax: `cpu_clk = 50.79 MHz`, `CLOCK_50 = 229.20 MHz`
  - Setup / Hold Slack (Slow 85C): `cpu_clk` `+10.857 ns / +0.403 ns`; `CLOCK_50` `+15.242 ns / +0.402 ns`
  - Setup / Hold Slack (Slow 0C): `cpu_clk` `+11.458 ns / +0.353 ns`; `CLOCK_50` `+15.637 ns / +0.354 ns`
  - Setup / Hold Slack (Fast 0C): `cpu_clk` `+15.168 ns / +0.182 ns`; `CLOCK_50` `+17.627 ns / +0.182 ns`
  - Measured Critical Path (Slow 85C): Half-cycle Writeback path (`20.0 ns` relationship at 40 ns period) from `controller:c|flopr:controlregW|q[0]` through `resultmux` to `regfile_dbg:rf|regs[7][18]` (`negedge cpu_clk` write), Arrival = `12.088 ns`, Required = `22.945 ns`, Slack = `+10.857 ns` (closely balanced with the complementary `negedge -> posedge` register-read path `regs[2][15] -> regE|q[126]` at `+10.888 ns`).

## 4. Physical Hardware Status
- **Verified on Terasic DE2-115 (`EP4CE115F29C7`):** Bitstream `fpga/de2_115/output_files/de2_115.sof` (SHA-256 `926E98BE183E24AD3BE9A0A4FE82DBD815FEA1B56CBC4CB25E9BB12541B6EB33`) was programmed via JTAG and verified on hardware running `riscvtest64.txt` in `LAB17` mode.
- **Photographic Evidence & Checklist:** 12 upright board photographs (`results/hardware/photos/01_reset.jpg`–`12_mem100_25.jpg`, embedded as Figures 26–31 in `docs/Pipelined_RISCV_DSD_Lab_Report.docx`) and the full verification table are archived in `results/hardware/de2_115_hardware_test_checklist.md` (11/13 direct PASS, row 4 taken-`beq` flush confirmed indirectly via post-branch C14 + `jal`/`sw` flush photos, row 13 auto-run mode partial — `done=1` latched past cycle 26 at `0x002C`).
