# Deliberate Bug Injection & Fault-Detection Report (Lab 2)

Five classic RTL defects (exceeding the minimum of 3) were injected into isolated temporary copies of `src/` (leaving production RTL clean) and tested against the regression suite. **Detection Rate: 5 / 5 (100%).** Verbatim logs are archived in `verification/bug_injection/*.log`.

| Bug ID | Module | Injected Defect | Detecting Testbench | Verbatim First Failure Output | Corrective Action |
|---|---|---|---|---|---|
| **B1** | `src/hex7seg.v` | Uppercase `8`-like pattern `7'b0000000` for digit `4'hB` instead of lowercase `b` (`7'b0000011`) | `tb_hex7seg` | `ERROR hex=b: seg=0000000 (expected 0000011)` | Restore `4'hB: seg = 7'b0000011;` |
| **B2** | `src/alu4.v` | Used ADD overflow formula `(~(a[3]^b[3])) & (y[3]^a[3])` for `SUB` | `tb_alu4` | `ERROR SUB 3-5 borrow: A=3 B=5 op=001 -> Y=e NVCZ=1100 (exp Y=e NVCZ=1000)` | Restore `v = (a[3] ^ b[3]) & (y[3] ^ a[3]);` |
| **B3** | `src/bcd_counter.v` | Manual p. 16 classic bug: `assign co = (q == MAX);` (omitted `en &&`) | `tb_tick_bcd` | `ERROR: co0 asserted while tick=0 (missing en gating!)` | Restore `assign co = en && (q == MAX);` |
| **B4** | `src/lfsr8.v` | Manual p. 22 Q2 non-primitive 2-tap feedback `q[7] ^ q[6]` (period 63 < 255) | `tb_shift_lfsr` | `ERROR LFSR[4]: got 10 (exp 11)` | Restore primitive polynomial `q[7] ^ q[5] ^ q[4] ^ q[3]` |
| **B5** | `src/knight_rider.v` | Shifted left instead of reversing right at MSB `q[N-1]`, shifting `1` out to `0` | `tb_shift_lfsr` | `ERROR KR18 one-hot violated: 000000000000000000` (`251 errors -> FAIL`) | Restore `q <= {1'b0, q[N-1:1]};` on MSB reversal |
