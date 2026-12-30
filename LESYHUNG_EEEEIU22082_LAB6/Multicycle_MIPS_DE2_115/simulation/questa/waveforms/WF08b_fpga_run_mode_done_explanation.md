# WF08b — DE2-115 FPGA Wrapper: RUN Mode Completion & `Done` LED (`cpu_board`)
- **Testbench / WLF:** `tb_cpu_board.wlf` (Lab 11, zoomed `5350–5850 ns`)
- **Screenshot:** `../screenshots/WF08b_fpga_run_mode_done.png`
- **Signals Shown:** `clk`, `run`, `cclk`, `state`, `cycles`, `pc`, `instr`, `adr`, `writedata`, `mw`, `done`, `sel`, `addr`, `value`.
- **Verification Proof:**
  - With `run=1`, the divider drives `cclk` automatically until cycle 62 (`5780 ns`) when `sw $2, 84($0)` asserts `mw=1` with `adr=00000054` and `writedata=00000007`, latching `done=1` (`LEDR[9]`) and allowing readback of `R[2]=7, R[7]=7, Mem[80]=7, Mem[84]=7, cycles=62`.
