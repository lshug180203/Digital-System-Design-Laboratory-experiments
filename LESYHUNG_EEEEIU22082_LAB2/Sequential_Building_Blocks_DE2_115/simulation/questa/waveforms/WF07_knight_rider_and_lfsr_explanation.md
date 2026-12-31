# WF07 — Knight Rider Bidirectional Shift Register & 8-Bit LFSR (`knight_rider`, `lfsr8`)
- **Testbench / WLF:** `tb_shift_lfsr.wlf` (Experiment 5)
- **Screenshot:** `../screenshots/WF07_knight_rider_and_lfsr.png`
- **Verification Proof:** Reproduces Manual Figure 8: `lfsr_q` steps through `01, 02, 04, 08, 11, 23, 47, 8E, 1C, 38, 71, E2`; `kr6_q` bounces cleanly at MSB (`100000 -> 010000` at `65 ns`, `lfsr_q=47`) and LSB (`000001 -> 000010` at `115 ns`, `lfsr_q=E2`) without ever duplicating or losing the `1` bit; `seed=0x00` is safely replaced with `0x01` (`125 ns`), followed by `seed=0xB8` load (`135 ns`).
