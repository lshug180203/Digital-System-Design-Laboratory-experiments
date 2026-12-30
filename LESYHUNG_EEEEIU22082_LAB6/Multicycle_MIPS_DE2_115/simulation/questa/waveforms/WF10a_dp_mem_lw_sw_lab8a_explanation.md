# WF10a — Datapath Stage 3a: `sw` and `lw` (`dp_mem`)
- **Testbench / WLF:** `tb_dp_mem.wlf` (Lab 8a, zoomed `90–225 ns`)
- **Screenshot:** `../screenshots/WF10a_dp_mem_lw_sw_lab8a.png`
- **Signals Shown:** `sname`, `pc`, `adr`, `writedata`, `readdata`, `data` (MDR), `aluout`, `wd3`, `writereg`, `regwrite`, `iord`, `memtoreg`.
- **Verification Proof:**
  - `sw` (`118 ns`, S5): `iord=1` drives `adr=ALUOut=0x50` while `writedata=0x0c` writes to data memory.
  - `lw` (`198 ns`, S3 -> `208 ns`, S4): `iord=1` reads `readdata=0x0c` into `data` (MDR), then `memtoreg=1, regwrite=1` writes `wd3=0x0c` into `$4`.
