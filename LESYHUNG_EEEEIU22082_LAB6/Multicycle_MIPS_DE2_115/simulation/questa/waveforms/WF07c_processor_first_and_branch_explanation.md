# WF07c — Complete Processor Branch Execution (`beq` Not-Taken & Taken)
- **Testbench / WLF:** `tb_top_manual.wlf` (Lab 10, zoomed `260–375 ns`)
- **Screenshot:** `../screenshots/WF07c_processor_first_and_branch.png`
- **Signals Shown:** `state`, `pc`, `instr`, `srca`, `srcb`, `aluresult`, `aluout`, `zero`, `branch`, `pcen`.
- **Verification Proof:**
  - At `285 ns`, `beq $5, $7, end` (`10a7000a`) computes `0xB - 0x3 = 8` (`zero=0`), holding `pcen=0` so `PC` stays `0x1C` (not taken).
  - At `355 ns`, `beq $4, $0, around` (`10800001`) computes `0 - 0 = 0` (`zero=1`), asserting `pcen=1` so `PC` loads `ALUOut = 0x00000028` (taken, skipping `0x24`).
