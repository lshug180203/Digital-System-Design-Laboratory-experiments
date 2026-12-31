# Deliberate Bug Injection & Fault-Detection Report (Lab 3)

Five classic FSM, controller-datapath, and memory defects (exceeding the minimum of 3) were injected into isolated temporary copies of `src/` and executed against the regression suite. **Detection Rate: 5 / 5 (100%).** Verbatim logs are archived in `verification/bug_injection/*.log`.

| Bug ID | Module | Injected Defect | Detecting Testbench | Verbatim First Failure Output | Corrective Action |
|---|---|---|---|---|---|
| **B1** | `src/key_pulse.v` | Level output `assign pulse = ~s2;` instead of falling-edge `s3 & ~s2` | `tb_key_pulse` | `ERROR Press #1 produced 10 pulses (expected 1)` | Restore `assign pulse = s3 & ~s2;` |
| **B2** | `src/seq1011_moore.v` | Non-overlapping return `S4 -> S0` instead of `x ? S1 : S2` | `tb_seq1011` | `ERROR Moore post-edge z=0 (exp 1) for bit=1` | Restore `S4: nx = x ? S1 : S2;` |
| **B3** | `src/tl_fsm.v` | Removed `t > T_SHORT` guard on pedestrian shortening (`t` reloads `2` endlessly) | `tb_tl_unit` (watchdog) | `ERROR watchdog timeout: traffic light stuck in state=0 t=2 req=1` | Restore `&& (t > T_SHORT)` guard |
| **B4** | `src/scroller.v` | Off-by-one address wrap `addr == LEN` instead of `LEN - 5'd1` | `tb_rom_scroller` | `ERROR scroller wrap at LEN=28 failed: addr_o=28` | Restore `if (addr == LEN - 5'd1)` |
| **B5** | `src/recorder.v` | Omitted `len != 5'd0` guard, allowing entry into `PLAY` when memory is empty | `tb_lab3_ex5` | `tb_lab3_ex5: ... 1 errors -> FAIL` (`PLAY` entered after `clear`) | Restore `if (mode && (len != 5'd0))` |
