# Hardware test tables — copy into Word

Fill the **Observed** and **Photo** columns only after testing your actual DE2-115 board. Expected values below follow the manual. `STUDENT_ID` is set to the four hex digits you choose.

## Experiment 1 — Hex-to-7-segment decoder

| Step | Input | Expected HEX7 ... HEX0 | Observed | Photo |
|---|---|---|---|---|
| 1 | SW=0x0000, SW17=0 | ID ID ID ID 0 0 0 0 | | [Insert photo] |
| 2 | SW[15:0]=0x1234 | ID ID ID ID 1 2 3 4 | | [Insert photo] |
| 3 | SW[15:0]=0xABCD | ID ID ID ID A b C d | | [Insert photo] |
| 4 | SW[15:0]=0x0F96 | ID ID ID ID 0 F 9 6 | | [Insert photo] |
| 5 | SW17=1 | ID ID ID ID (HEX3-HEX0 dark) | | [Insert photo] |

## Experiment 2 — 4-bit ALU

| A | B | op | Expected Y (HEX0) | Expected NVCZ | Observed | Photo |
|---:|---:|---|---|---|---|---|
| 3 | 4 | 000 ADD | 7 | 0000 | | |
| 7 | 1 | 000 ADD | 8 | 1100 | | |
| 9 | 8 | 000 ADD | 1 | 0110 | | |
| 6 | 6 | 001 SUB | 0 | 0011 | | |
| 3 | 5 | 001 SUB | E | 1000 | | |
| 8 | 1 | 001 SUB | 7 | 0110 | | |
| C | A | 010 AND | 8 | 1000 | | |
| C | A | 011 OR | E | 1000 | | |
| C | A | 100 XOR | 6 | 0000 | | |
| 5 | 0 | 101 NOT | A | 1000 | | |
| 9 | 0 | 110 SHL | 2 | 0010 | | |
| 9 | 0 | 111 SHR | 4 | 0010 | | |

## Experiment 3 — Latch / flip-flop / register

| Step | Action | Expected | Observed | Photo |
|---|---|---|---|---|
| 1 | Press KEY1 reset, SW1=0 | async FF/register reset; latch has no reset | | |
| 2 | SW1=1; toggle SW0 | LEDR0 follows SW0; LEDR1/2 unchanged | | |
| 3 | SW1=0; toggle SW0 | LEDR0 holds last value | | |
| 4 | SW0=1; press KEY0 once | LEDR1=LEDR2=1 at clock edge | | |
| 5 | SW0=0; do not press KEY0 | LEDR1/2 remain 1 | | |
| 6 | SW0=1; press KEY0; hold KEY1 | async LEDR1->0 immediately; sync LEDR2 stays 1 | | |
| 7 | Keep KEY1 down; press KEY0 | sync LEDR2->0 on edge | | |
| 8 | SW[17:10]=A5, SW2=0; press KEY0 | HEX1-HEX0 unchanged | | |
| 9 | SW2=1; press KEY0 | HEX1-HEX0=A5; LEDR17:10=10100101 | | |

## Experiment 4 — Stopwatch

| Step | Action | Expected | Observed | Photo |
|---|---|---|---|---|
| 1 | Press KEY3; SW0=1 | 00:00, seconds increment once per second, LEDG0 toggles | | |
| 2 | Compare with phone stopwatch for 60 s | 01:00 after 60 s, error <1 s | | |
| 3 | SW0=0 for 10 s then SW0=1 | display freezes then resumes same value | | |
| 4 | Press KEY0 | 00:00 | | |
| 5 | SW17=1 fast mode | 1 displayed minute per 0.6 s; 59:59 wraps to 00:00 | | |
| 6 | Compilation report | record Fmax, registers, logic elements | | [Insert report screenshot] |

## Experiment 5 — Knight Rider and LFSR

| Step | Action | Expected | Observed | Photo |
|---|---|---|---|---|
| 1 | Press KEY3 | LEDR0 on; LFSR=01 | | |
| 2 | SW[1:0]=00,01,10,11 | bounce at 2,5,10,20 steps/s | | |
| 3 | SW2=1 then SW2=0 | 01 02 04 08 11 23 47 8E 1C 38 71 E2 ... | | |
| 4 | SW[17:10]=00; press KEY1 | LFSR becomes 01 (zero seed rejected) | | |
| 5 | SW[17:10]=B8; press KEY1; run | sequence starts at B8, never reaches 00 | | |

## Experiment 6 — Mixed VHDL/Verilog stopwatch

| Step | Action | Expected | Observed | Photo |
|---|---|---|---|---|
| 1 | Set lab2_ex6 as top; compile | four `bcd_counter_vhd` instances visible in RTL Viewer | | [Insert RTL Viewer] |
| 2 | Run stopwatch tests from Experiment 4 | behaviour identical to Verilog version | | |
| 3 | Compare Flow Summary ex4 vs ex6 | record LEs and registers; explain difference | | [Insert compilation reports] |
