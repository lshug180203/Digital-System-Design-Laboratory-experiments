# WF01 — Hex-to-7-Segment Decoder Truth Table (`hex7seg`)
- **Testbench / WLF:** `tb_hex7seg.wlf` (Experiment 1)
- **Screenshot:** `../screenshots/WF01_hex7seg_truth_table.png`
- **Signals Shown:** `hex[3:0]`, `seg[6:0]`, `exp_seg[6:0]`, `errors`.
- **Verification Proof:** Sweeps all 16 hexadecimal digits `0x0..0xF` (`5 ns` per digit), matching `exp_seg` bit-for-bit (`errors = 0`), with cursors highlighting Pre-Lab Question 1 digits `2` (`0100100`), `7` (`1111000`), `b` (`0000011`), and `E` (`0000110`).
