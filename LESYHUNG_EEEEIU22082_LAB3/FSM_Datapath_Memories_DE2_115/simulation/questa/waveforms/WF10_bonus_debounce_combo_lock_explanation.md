# WF10 — Bonus Extension: Switch Debouncer & Programmable 4-Digit Combination Lock (`lab3_bonus_lock`)
- **Testbench / WLF:** `tb_lab3_bonus.wlf` (Section III Bonus Extension, `100–7360 ns`)
- **Screenshot:** `../screenshots/WF10_bonus_debounce_combo_lock.png`
- **Verification Proof:** Rapid `SW[16]` contact chatter (`320 ns`) is completely filtered out by `sw_debounce`, whereas a stable assertion generates a single `sw_enter` pulse (`610 ns`); entering `2-0-8-2` unlocks `LEDG[8]=1` (`1950 ns`, cursor `1980 ns`); `SW[17]=1` reprograms the code RAM to `5-A-3-C` (`2070–2770 ns`, verified by unlocking at `4430 ns`, cursor `4460 ns`); and three wrong attempts lock the FSM in `ST_ALARM` with `LEDR[17]=1` (`7030 ns`, cursor `7100 ns`).
