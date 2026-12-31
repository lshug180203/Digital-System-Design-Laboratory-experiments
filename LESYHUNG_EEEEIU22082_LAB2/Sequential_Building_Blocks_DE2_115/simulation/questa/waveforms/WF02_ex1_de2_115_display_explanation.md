# WF02 — Experiment 1 DE2-115 Multi-Digit Display (`lab2_ex1`)
- **Testbench / WLF:** `tb_lab2_ex1.wlf` (Experiment 1 Board Wrapper)
- **Screenshot:** `../screenshots/WF02_ex1_de2_115_display.png`
- **Verification Proof:** `HEX7..HEX4` continuously display `2082` (`EEEEIU22082`), while `HEX3..HEX0` decode `0000`, `1234`, `ABCD` (`25 ns`), `0F96` (`35 ns`), blank cleanly to `1111111` (`0x7F`) when `SW[17]=1` (`45 ns`), and restore `2082` (`55 ns`).
