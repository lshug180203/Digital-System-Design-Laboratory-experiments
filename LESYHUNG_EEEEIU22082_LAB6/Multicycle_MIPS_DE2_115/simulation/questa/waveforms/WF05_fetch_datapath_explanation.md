# WF05 — Datapath Stage 1: Fetch Path (`dp_fetch`)
- **Testbench / WLF:** `tb_dp_fetch.wlf` (Lab 6)
- **Screenshot:** `../screenshots/WF05_fetch_datapath.png`
- **Signals Shown:** `clk`, `reset`, `pcen`, `irwrite`, `pc`, `adr`, `readdata`, `instr`, `dut/aluresult`.
- **Verification Proof:**
  - On each FETCH rising edge (`15, 35, 55, 75 ns`) with `pcen=1, irwrite=1`, `IR` latches `readdata = Mem[PC]` while `PC` advances to `aluresult = PC + 4` (`0 -> 4 -> 8 -> c -> 10`).
  - On alternating HOLD edges (`25, 45, 65 ns`) with `pcen=0, irwrite=0`, both `PC` and `IR` remain unchanged.
