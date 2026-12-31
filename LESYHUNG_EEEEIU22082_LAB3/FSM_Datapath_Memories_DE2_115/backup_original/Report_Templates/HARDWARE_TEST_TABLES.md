# Lab 3 — Hardware Test Tables (copy into Word; fill Observed and insert kit photos)

## Experiment 1 — Synchronizer and Edge Detector

| Step | Action | Expected | Observed / Photo |
|---:|---|---|---|
| 1 | Press KEY3 (reset) | HEX1-0 = 00, HEX7-4 = 0000 | |
| 2 | Press KEY1 five times (short and long presses) | HEX1-0 = 05; one count per press independent of hold duration | |
| 3 | Hold KEY1 about 1 s | HEX7-4 grows by about 0x02FA (approx. 763 counts/s in upper 16 bits) | |
| 4 | Watch LEDG0 while pressing | One-clock pulse, about 20 ns at 50 MHz | |
| 5 | Press KEY0 | Both counters cleared | |

## Experiment 2 — Overlapping 1011 Moore and Mealy FSMs

| Bit # | SW0 | Mealy z before press | Moore state after | Moore z after | Mealy state after | Observed / Photo |
|---:|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0 | 1 | 0 | 1 | |
| 2 | 0 | 0 | 2 | 0 | 2 | |
| 3 | 1 | 0 | 3 | 0 | 3 | |
| 4 | 1 | 1 | 4 | 1 | 1 | |
| 5 | 0 | 0 | 2 | 0 | 2 | |
| 6 | 1 | 0 | 3 | 0 | 3 | |
| 7 | 1 | 1 | 4 | 1 | 1 | |
| 8 | 1 | 0 | 1 | 0 | 1 | |
| 9 | 0 | 0 | 2 | 0 | 2 | |
| 10 | 1 | 0 | 3 | 0 | 3 | |
| 11 | 1 | 1 | 4 | 1 | 1 | |

Expected final detection count HEX5-HEX4 = 03; LEDR[7:0] = 10111011.

## Experiment 3 — Traffic-Light Controller

| Step | Action | Expected | Observed / Photo |
|---:|---|---|---|
| 1 | Press KEY3; SW17=0 | State 0: NS green, EW red; HEX0 counts 8,7,…,1 | |
| 2 | Observe full cycle | States 0-1-2-3-4-5-0 with 8,2,1,8,2,1 s (22 s total) | |
| 3 | Check every state | Exactly one lamp per road; never green on both roads | |
| 4 | Press KEY1 when HEX0=7 in state 0 | LEDG4 on; HEX0 changes to 2; yellow follows after 2 s; LEDG4 off | |
| 5 | Press KEY1 when HEX0=2 in state 3 | No shortening (2 s or less remain) | |
| 6 | Set SW17=1 | Same sequence 10x faster | |
| 7 | Compilation report | State Machine Viewer: 6 states; record measured Fmax | |

## Experiment 4 — ROM Message Scroller

| Step | Action | Expected | Observed / Photo |
|---:|---|---|---|
| 1 | Press KEY3; SW[1:0]=00 | Blank initially; H appears on HEX0 and moves left at 1 char/s | |
| 2 | After 5 characters | HEX4..HEX0 = H E L L O | |
| 3 | Wait to end of message | Student ID scrolls through, message repeats; LEDR[4:0] counts 0–27 | |
| 4 | Set SW[1:0]=01,10,11 | 2, 4, 8 characters/s | |
| 5 | Set SW2=1 | Scrolling pauses | |
| 6 | Fitter report | Record whether ROM uses M9K or logic elements | |

## Experiment 5 — RAM Pattern Recorder and Player

| Step | Action | Expected | Observed / Photo |
|---:|---|---|---|
| 1 | Press KEY3; SW17=0 | LEDG0 on (REC), HEX7-6=00, HEX4=0 | |
| 2 | Store 3C, A5, 81 | len=03, address=3 | |
| 3 | Set SW17=1 | LEDG1 on; 3C, A5, 81, 3C… at 2 words/s | |
| 4 | SW17=0, store 0F, then SW17=1 | 3C, A5, 81, 0F, 3C…; len=04 | |
| 5 | Record until len=16 | LEDG2 on; further KEY1 presses ignored | |
| 6 | SW17=0, press KEY0, then SW17=1 | len=00; PLAY not entered; LEDG0 remains on | |
| 7 | Compilation report | RAM Summary: ram16x8 in M9K, 128 bits; record Fmax | |
