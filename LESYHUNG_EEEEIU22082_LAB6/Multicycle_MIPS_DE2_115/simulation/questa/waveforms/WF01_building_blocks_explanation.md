# WF01 — Building Blocks (`flopenr`, `mux4`, `signext`, `sl2`)
- **Testbench / WLF:** `tb_building_blocks_wave.wlf` (Labs 1 & 2)
- **Screenshot:** `../screenshots/WF01_building_blocks.png`
- **Signals Shown:** `clk`, `reset`, `en`, `d`, `q` (`flopenr #(32)`); `sel`, `d0..d3`, `mux_y` (`mux4 #(32)`); `imm`, `signimm`, `signimm_sl2` (`signext`, `sl2`).
- **Verification Proof:**
  1. `flopenr`: Held at `00000000` during `reset=1`; loads `00000004` at `15 ns` (`en=1`); holds `00000004` across `25 ns` and `35 ns` when `en=0` despite `d=00000008`; loads `00000008` at `45 ns` (`en=1`); clears asynchronously at `52 ns` mid-cycle when `reset=1`.
  2. `mux4`: Routes `d0..d3` cleanly for `sel = 00, 01, 10, 11` with zero glitches or latches.
  3. `signext` & `sl2`: Sign-extends `0005 -> 00000005` (`<<2 = 00000014`), `fff7 (-9) -> fffffff7` (`<<2 = ffffffdc`), `8000 -> ffff8000` (`<<2 = fffe0000`), and `7fff -> 00007fff` (`<<2 = 0001fffc`).
