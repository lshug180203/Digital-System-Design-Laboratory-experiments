# FSM & Protocol Coverage Report (`mips_monitor`)

## 1. Baseline Benchmark Program (`prog/main/memfile.asm`, Lab 10)
Transcript source: `simulation/questa/logs/tb_top.log`
- **Instructions executed:** 16 (of 18 stored; `0x24` and `0x40` skipped by taken `beq` and `j`)
- **Total cycles:** 62 (**CPI = 3.875**)
- **Protocol Assertions (`A1..A8`):** **0 failures**
- **State Visits (`S0..S12`):**
  `S0:17  S1:16  S2:3  S3:1  S4:1  S5:2  S6:7  S7:7  S8:2  S9:3  S10:3  S11:1  S12:0`
- **Baseline Coverage:** **12 / 12 states (100%)**, **17 / 17 transitions (100%)**

## 2. Extended Directed Test Program (`prog/bne_test.asm`, Lab 12)
Transcript source: `simulation/questa/logs/tb_top_bne.log`
- **Instructions executed:** 26 (exercising `bne` taken forward, taken backward 3× in a countdown loop computing `4+3+2+1=10`, not-taken loop exit, plus all 10 baseline instructions)
- **Total cycles:** 97 (**CPI = 3.730**)
- **Protocol Assertions (`A1..A8`):** **0 failures** (including new assertions: `Branch` only in `S8`, `BNE` only in `S12`, mutual exclusion of `Branch` and `BNE`)
- **State Visits (`S0..S12`):**
  - Baseline states `S0..S11`: 12 / 12 visited
  - Extended state `S12 (BNEEX)`: visited 5 times (1 forward taken + 3 backward loop taken + 1 not-taken exit)
- **Extended Coverage:** **13 / 13 states (100%)**, **19 / 19 transitions (100%)**
