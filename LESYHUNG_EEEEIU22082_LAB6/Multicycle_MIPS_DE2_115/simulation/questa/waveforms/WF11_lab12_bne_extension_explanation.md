# WF11 — Lab 12 `bne` Extension (`prog/bne_test.asm`)
- **Testbench / WLF:** `tb_top_bne.wlf` (Lab 12, zoomed `130–630 ns`)
- **Screenshot:** `../screenshots/WF11_lab12_bne_extension.png`
- **Signals Shown:** `state`, `pc`, `instr`, `bne`, `zero`, `pcen`, `aluresult`, `aluout`, `wd3`, `regwrite`, `memwrite`, `writereg`.
- **Verification Proof:**
  1. Forward taken `bne $2, $3, loop` (`14430001`) at `165 ns`: `state=12, bne=1, zero=0 -> pcen=1`, jumping to `0x14` (skipping trap at `0x10`).
  2. Backward loop `bne $2, $0, loop` (`1440fffd`) at `275 ns` repeats 3 times while `$3` accumulates `4+3+2+1=10`.
  3. Loop exit at `605 ns` (`$2 == 0`): `state=12, bne=1, zero=1 -> pcen=0`, falling through cleanly to `0x20`.
