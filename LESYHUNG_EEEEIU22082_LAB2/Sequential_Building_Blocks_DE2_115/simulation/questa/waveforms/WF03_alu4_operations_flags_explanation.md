# WF03 — 4-Bit ALU Operations & Flags (`alu4`)
- **Testbench / WLF:** `tb_alu4.wlf` (Experiment 2, first 60 ns showing all 12 manual test rows)
- **Screenshot:** `../screenshots/WF03_alu4_operations_flags.png`
- **Verification Proof:** Demonstrates all 8 opcodes (`ADD, SUB, AND, OR, XOR, NOT, SHL, SHR`) and exact `N, V, C, Z` flags, including signed overflow `7 + 1 = 8` (`NVCZ=1100` at `7 ns`), `9 + 8 = 1` (`NVCZ=0110` at `12 ns`), `8 - 1 = 7` (`NVCZ=0110` at `27 ns`), and shift carry-out (`52 ns`).
