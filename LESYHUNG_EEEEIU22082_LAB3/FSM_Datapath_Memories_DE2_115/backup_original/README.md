# DSD Lab 3 — FSMs, Controller-Datapath Design and Memories

This package is based on the newly uploaded `DSD_Lab3` manual only. It contains five independent DE2-115 Quartus projects (one per experiment), separate EDA Playground bundles, and an extra mixed-language/VHDL Moore variant for Experiment 2.

## Start quickly

For each experiment, open its `Quartus/*.qpf` and choose **Processing → Start Compilation**. Each project has a local copy of its required Verilog/VHDL source files; no source path points outside that experiment folder.

For browser simulation, open its `EDA_Playground` folder and paste `design.v` and `testbench.v` into the Design/Testbench panes. Select Icarus Verilog and enable Open EPWave after run. Experiment 2's VHDL Moore implementation has a separate GHDL-only folder.

## Experiments

1. `Experiment1_Synchronizer` — two-flop synchronizer, falling-edge pulse, press counter vs level counter.
2. `Experiment2_Sequence_Detector` — overlapping 1011 Moore/Mealy FSMs; optional VHDL Moore implementation in `Quartus_VHDL_Moore`.
3. `Experiment3_Traffic_Light` — six-state Moore controller, down-counter datapath and pedestrian shortening.
4. `Experiment4_ROM_Scroller` — synchronous 32x7 case-ROM, 56-bit eight-character scroller, student ID parameter.
5. `Experiment5_RAM_Recorder` — synchronous 16x8 read-first RAM, REC/WRITE/PLAY controller, full/clear handling.

## Board and tool target

- Board: Terasic DE2-115.
- FPGA: Cyclone IV E EP4CE115F29C7.
- Quartus target syntax: Verilog-2001 plus VHDL for the optional Ex2 variant.
- CLOCK_50: 50 MHz; SDC period 20.000 ns.
- Active-low buttons: KEY[3:0]. KEY[3] is active-low reset (`rst_n=KEY[3]`).
- Switches: SW[17:0], LEDR[17:0], LEDG[8:0], HEX0–HEX7 active-low.

## Important setup before compiling/programming

The QSF files include DE2-115 pin locations for the standard CLOCK_50, KEY, SW, LEDR, LEDG and HEX resources. The I/O standards for KEY/SW/HEX banks depend on the physical JP6/JP7 jumper settings; verify the board's bank voltages and the DE2-115 User Manual before programming. Do not assume a jumper position.

For Experiment 4, change the `STUDENT_ID` parameter in the `lab3_ex4` top-level module to the eight hexadecimal digits of your student ID. The default is `32'h00000000` as a placeholder.

## Verification status

- RTL and testbenches generated.
- Static checks performed on top-level names, source paths, module declarations and package structure.
- Python reference checks performed for the 1011 sequence, ROM message length/ordering, traffic cycle duration and RAM depth/width.
- Icarus/Questa/GHDL simulation: not run in this build environment.
- Quartus compilation: not run.
- `.sof` generation and physical DE2-115 programming: not performed.
