# WF03 — 32×32 Register File (`regfile`)
- **Testbench / WLF:** `tb_regfile.wlf` (Lab 4)
- **Screenshot:** `../screenshots/WF03_regfile.png`
- **Signals Shown:** `clk`, `we3`, `wa3`, `ra1`, `ra2`, `wd3`, `rd1`, `rd2`.
- **Verification Proof:**
  - Registers `$1..$31` are written synchronously on `posedge clk` (`wa3=31, wd3=1f1f1f1f` at `315 ns`), while `$0` always reads `00000000`.
  - Simultaneous combinational reads on `ra1` and `ra2` return independent register values (`326 ns`).
  - At active cursor `356 ns`, after a rising edge with `we3=0, wa3=5, wd3=deadbeef`, reading `ra1=5` confirms `rd1=05050505` (write enable properly blocks modification).
