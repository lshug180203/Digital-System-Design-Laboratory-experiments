# WF08 — `16 x 8` M9K Synchronous RAM Read-First Semantics (`ram16x8`)
- **Testbench / WLF:** `tb_ram_recorder.wlf` (Experiment 5 RAM Unit)
- **Screenshot:** `../screenshots/WF08_ram16x8_read_first.png`
- **Verification Proof:** Proves Cyclone IV E M9K read-during-write *old-data* behavior: `0x3C` is written at `5 ns` and read at `15 ns`; when `0xA5` overwrites `addr=0` at `25 ns` (`we=1`), `dout` outputs the **old data `0x3C`** (`26 ns`), and outputs the **new data `0xA5`** on the next clock (`36 ns`).
