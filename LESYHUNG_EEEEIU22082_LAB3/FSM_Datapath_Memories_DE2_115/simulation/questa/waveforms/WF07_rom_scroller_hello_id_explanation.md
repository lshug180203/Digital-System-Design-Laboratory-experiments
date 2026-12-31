# WF07 — Synchronous `32 x 7` ROM 8-Display Message Scroller (`lab3_ex4`)
- **Testbench / WLF:** `tb_lab3_ex4.wlf` (Experiment 4 Board Top-Level, `50–5090 ns`)
- **Screenshot:** `../screenshots/WF07_rom_scroller_hello_id.png`
- **Verification Proof:** Verifies 1-clock synchronous ROM read feeding the 56-bit shift register: after 5 steps (`890 ns`, cursor `950 ns`), `HEX4..HEX0` show `H E L L O`; `SW[2]=1` freezes `a=5` (`1200 ns`); resuming scrolls through the entire message to `a=25` (`4570 ns`, cursor `4630 ns`), where `HEX7..HEX0` display Student ID `00022082` (`EEEEIU22082`), before wrapping `27 -> 0` at `5050 ns`.
