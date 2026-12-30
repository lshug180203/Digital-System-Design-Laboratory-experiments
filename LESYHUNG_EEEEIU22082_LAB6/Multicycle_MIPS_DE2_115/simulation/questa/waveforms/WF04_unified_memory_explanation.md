# WF04 — Unified 64×32 Instruction/Data Memory (`mem`)
- **Testbench / WLF:** `tb_mem.wlf` (Lab 5)
- **Screenshot:** `../screenshots/WF04_unified_memory.png`
- **Signals Shown:** `clk`, `we`, `a`, `wd`, `rd`.
- **Verification Proof:**
  - Program words `0..3` (`a = 0x00..0x0C`) read `20020005, 2003000c, 2067fff7, 00e22025` asynchronously from `memfile.dat` (cursor `2 ns`).
  - Data words `20..29` (`a = 0x50..0x74`) are written synchronously with `we=1` (`A0000014..A000001D`, cursor `50 ns`) and read back verbatim (active cursor `100 ns`: `a=00000060 -> rd=a0000018`) without disturbing program memory.
