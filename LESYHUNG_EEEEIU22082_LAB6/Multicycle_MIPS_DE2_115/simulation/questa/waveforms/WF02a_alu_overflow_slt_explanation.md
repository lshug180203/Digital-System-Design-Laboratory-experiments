# WF02a — 32-Bit ALU & Signed-Overflow SLT (`alu`)
- **Testbench / WLF:** `tb_alu.wlf` (Lab 3, 20 vectors including 6 signed-overflow SLT cases)
- **Screenshot:** `../screenshots/WF02a_alu_overflow_slt.png`
- **Signals Shown:** `n`, `alucontrol`, `zero`, `dut/ovf`, `a`, `b`, `result`, `exp_result`.
- **Verification Proof:**
  - All 5 operations (`000` AND, `001` OR, `010` ADD, `110` SUB, `111` SLT) match `exp_result` across all 20 vectors with 0 errors.
  - At cursor `14 ns` (vector `#14`: `a=80000000`, `b=7fffffff`) and active cursor `16 ns` (vector `#16`: `a=80000000`, `b=00000001`), `ovf=1` corrects `sum[31]` via `sum[31] ^ ovf` so `result=00000001` (`zero=0`), proving overflow-safe signed comparison.
