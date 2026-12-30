# WF07b — Complete Processor Final Execution (`lw`, `j`, `sw`)
- **Testbench / WLF:** `tb_top_manual.wlf` (Lab 10, zoomed `515–635 ns`)
- **Screenshot:** `../screenshots/WF07b_processor_lw_j_sw.png`
- **Signals Shown:** `state`, `pc`, `instr`, `aluresult`, `aluout`, `regwrite`, `memwrite`, `iord`, `writereg`, `wd3`, `adr`, `writedata`, `readdata`.
- **Verification Proof:**
  1. `lw $2, 80($0)` (`8c020050`): traverses `S0->S1->S2(0x50)->S3(iord=1, rd=7)->S4(regwrite=1, writereg=2, wd3=7)` at `565 ns`.
  2. `j end` (`08000011`): enters `S11` at `595 ns` and loads `PC=0x44`, skipping `0x40`.
  3. `sw $2, 84($0)` (`ac020054`): traverses `S0->S1->S2(0x54)->S5(iord=1, memwrite=1, adr=0x54, writedata=7)` at `630 ns`.
