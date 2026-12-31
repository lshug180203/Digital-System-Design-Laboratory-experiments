# lab3_ex3 — Traffic-Light Controller: FSM + Timer Datapath

- Quartus project: `Quartus/lab3_ex3.qpf`
- Top-Level Entity: `lab3_ex3`
- EDA Playground: `EDA_Playground/design.v` + `EDA_Playground/testbench.v`
- Board: Terasic DE2-115, Cyclone IV E EP4CE115F29C7

Open the QPF and press **Processing → Start Compilation**. Review the compiler warnings, resource report, and TimeQuest Fmax before programming. Verify JP6/JP7 bank voltages before using KEY/SW/HEX pin standards.

Pedestrian requests made during yellow/all-red are retained and cause the next green phase to start at T_SHORT; requests made during a green phase shorten it on the next tick when more than T_SHORT seconds remain.
