# WF07a — Complete Multicycle MIPS Processor (Full 62-Cycle Benchmark)
- **Testbench / WLF:** `tb_top_manual.wlf` (Lab 10)
- **Screenshot:** `../screenshots/WF07a_processor_full.png`
- **Signals Shown:** `clk`, `reset`, `state`, `pc`, `instr`, `srca`, `srcb`, `aluresult`, `aluout`, `regwrite`, `memwrite`, `writereg`, `wd3`, `adr`, `writedata`, `readdata`.
- **Verification Proof:**
  - Full 16-instruction, 62-cycle execution (`CPI = 3.875`) from reset release (`22 ns`) through `addi $2=5` (`60 ns`), taken `beq` to `0x28` (`355 ns`), and final store `Mem[84]=7` (`630 ns`, `state=5, memwrite=1, adr=00000054, writedata=00000007`).
