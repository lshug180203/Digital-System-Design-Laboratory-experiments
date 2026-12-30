# WF06b — Integrated Controller (`controller`: `PCEn` & `ALUControl`)
- **Testbench / WLF:** `tb_controller.wlf` (Labs 9 & 12)
- **Screenshot:** `../screenshots/WF06b_controller_pcen.png`
- **Signals Shown:** `clk`, `reset`, `op`, `funct`, `zero`, `state`, `branch`, `bne`, `pcen`, `alucontrol`.
- **Verification Proof:**
  - Confirms `pcen = pcwrite | (branch & zero) | (bne & ~zero)` and `alucontrol` generation across `beq` (`40 ns` `z=0->pcen=0`, `41 ns` `z=1->pcen=1`, `alucontrol=110`), R-type `sub` (`z=1->pcen=0`), and `bne` (active cursor `108 ns` `z=0->pcen=1`, `110–111 ns` `z=1->pcen=0`, `alucontrol=110`).
