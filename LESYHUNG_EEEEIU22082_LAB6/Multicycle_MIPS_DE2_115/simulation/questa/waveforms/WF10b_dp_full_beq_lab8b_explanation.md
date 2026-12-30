# WF10b — Datapath Stage 3b: `beq` Not-Taken & Taken (`datapath`)
- **Testbench / WLF:** `tb_dp_full.wlf` (Lab 8b, zoomed `245–360 ns`)
- **Screenshot:** `../screenshots/WF10b_dp_full_beq_lab8b.png`
- **Signals Shown:** `sname`, `pc`, `instr`, `srca`, `srcb`, `aluresult`, `aluout`, `pcnext`, `zero`, `pcen`.
- **Verification Proof:**
  - At `268 ns` (S8), `beq $5, $7, end` has `zero=0 -> pcen=0`, leaving `PC = 0x1C` (not taken).
  - At `338 ns` (S8), `beq $4, $0, around` has `zero=1 -> pcen=1`, loading `PC <- ALUOut = 0x28` (speculative BTA from S1).
