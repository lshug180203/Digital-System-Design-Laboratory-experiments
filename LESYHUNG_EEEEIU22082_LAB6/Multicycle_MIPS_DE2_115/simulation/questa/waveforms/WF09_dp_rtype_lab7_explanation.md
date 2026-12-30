# WF09 — Datapath Stage 2: R-Type & `addi` (`dp_rtype`)
- **Testbench / WLF:** `tb_dp_rtype.wlf` (Lab 7)
- **Screenshot:** `../screenshots/WF09_dp_rtype_lab7.png`
- **Signals Shown:** `clk`, `reset`, `sname`, `pc`, `instr`, `srca`, `srcb`, `aluresult`, `aluout`, `writereg`, `regwrite`.
- **Verification Proof:**
  - Demonstrates R-type execution (`or`, `and`, `add`, `slt`, `sub`) cycling `S0->S1->S6->S7`, computing `ALUOut` in S6 and writing destination `rd` in S7 (`$4=7`, `$5=4`, `$5=0xB`, `$6=0`, `$7=0xFFFFFFFD`).
