# WF10c — Datapath Stage 3b: Jump (`j`) & Final Store (`datapath`)
- **Testbench / WLF:** `tb_dp_full.wlf` (Lab 8b, zoomed `545–626 ns`)
- **Screenshot:** `../screenshots/WF10c_dp_full_jump_lab8b.png`
- **Signals Shown:** `sname`, `pc`, `instr`, `pcnext`, `adr`, `writedata`, `pcen`.
- **Verification Proof:**
  - At `578 ns` (`S11`), `j end` (`08000011`) asserts `pcen=1` with `pcsrc=10`, forming `pcnext = {PC[31:28], instr[25:0], 2'b00} = 0x00000044` and jumping directly to `end: sw $2, 84($0)` (`618 ns`, `adr=0x54, writedata=7`).
