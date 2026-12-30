# WF02b — ALU Decoder (`aludec`)
- **Testbench / WLF:** `tb_aludec.wlf` (Lab 3)
- **Screenshot:** `../screenshots/WF02b_aludec.png`
- **Signals Shown:** `aluop`, `funct`, `alucontrol`.
- **Verification Proof:**
  - Verifies all 7 truth-table rows: `aluop=00 -> 010` (ADD for `lw`/`sw`/`addi`, cursor `0 ns`), `aluop=01 -> 110` (SUB for `beq`/`bne`, cursor `1 ns`), and `aluop=10` decoding `funct` for `add` (`100000->010`), `sub` (`100010->110`), `and` (`100100->000`), `or` (`100101->001`), and `slt` (`101010->111`, active cursor `6 ns`).
