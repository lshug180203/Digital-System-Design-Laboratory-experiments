# WF08a — DE2-115 FPGA Wrapper: STEP Mode (`cpu_board`)
- **Testbench / WLF:** `tb_cpu_board.wlf` (Lab 11, zoomed `350–1200 ns`)
- **Screenshot:** `../screenshots/WF08a_fpga_step_mode.png`
- **Signals Shown:** `clk`, `btn_reset`, `btn_step`, `run`, `cclk`, `state`, `cycles`, `pc`, `instr`, `aluout`, `sel`, `addr`, `value`.
- **Verification Proof:**
  - With `run=0`, each debounced `btn_step` press generates exactly one rising edge on `cclk`, stepping `addi $2, $0, 5` cleanly through `S0 -> S1 (460 ns) -> S9 (660 ns) -> S10 (860 ns) -> S0 (1060 ns)` with `PC=00000004`, `IR=20020005`, `cycles=4`, and `R[2]=5`.
