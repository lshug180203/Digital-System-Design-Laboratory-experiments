`timescale 1ns/1ps
// top_de2_115: Terasic DE2-115 (Cyclone IV E EP4CE115F29C7, 50 MHz) top level
//              for the DSD Lab 8 Pipelined RISC-V Processor.
//
// Select the design by defining LAB0, LAB1, LAB2, LAB3, LAB5, or LAB17
// (defaults to LAB17 when no macro is passed via compiler/Quartus VERILOG_MACRO):
`ifndef LAB0
 `ifndef LAB1
  `ifndef LAB2
   `ifndef LAB3
    `ifndef LAB5
     `ifndef LAB17
      `define LAB17
     `endif
    `endif
   `endif
  `endif
 `endif
`endif
//
// Controls & Displays in LAB17 (full pipelined RISC-V processor):
//   CLOCK_50   : 50 MHz board oscillator (PIN_Y2)
//   KEY[0]     : Reset (active-low push button, debounced)
//   KEY[1]     : STEP clock (active-low push button, debounced; 1 press = 1 CPU cycle)
//   SW[4:0]    : Register index x[addr] or word address Mem[addr*4]
//   SW[7:5]    : Display select sel[2:0]
//                  000 PCF         001 InstrD      010 ALUResultM   011 reg x[addr]
//                  100 Mem[addr*4] 101 cycles      110 ResultW      111 WriteDataM
//   SW[8]      : Upper/lower 16-bit half select on HEX3..HEX0 (when SW[10] = 0)
//   SW[9]      : Run mode (0 = single-step via KEY[1], 1 = ~2.98 Hz auto clock)
//   SW[10]     : HEX display mode
//                  0 = Manual Table 17.1 layout: HEX3..HEX0 = selected 16-bit half,
//                      HEX4 = {ForwardAE, ForwardBE}, HEX5 = sel, HEX7..HEX6 = addr
//                  1 = Full 32-bit DE2-115 layout: HEX7..HEX0 = value[31:0]
//   LEDR[0]    : StallD (= StallF)
//   LEDR[1]    : FlushD
//   LEDR[2]    : FlushE
//   LEDR[4:3]  : ForwardBE[1:0]
//   LEDR[6:5]  : ForwardAE[1:0]
//   LEDR[7]    : cpu_clk
//   LEDR[8]    : MemWriteM
//   LEDR[9]    : done (latched when Mem[100] == 25)
//   LEDG[0]    : done (green completion LED)
//   LEDG[1]    : cpu_clk heartbeat
//   LEDG[2]    : MemWriteM
//   LEDG[5:3]  : {FlushE, FlushD, StallD}
//   LEDG[8:6]  : sel[2:0]
//
// In LAB0..LAB5 demo modes (lab_demos.v):
//   SW[9:0] -> demo inputs, LEDR[9:0] -> demo LEDs, HEX3..HEX0 -> 16-bit hex output.
module top_de2_115 (
    input         CLOCK_50,
    input  [3:0]  KEY,
    input  [17:0] SW,
    output [17:0] LEDR,
    output [8:0]  LEDG,
    output [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7
);
  wire [3:0] d0, d1, d2, d3, d4, d5, d6, d7;

`ifdef LAB17
  wire [31:0] value;
  wire [6:0]  hz;
  wire        mw, done, cclk;
  wire [15:0] half;

  // At 50 MHz: DIV=23 -> 50e6 / 2^24 ~= 2.98 Hz slow clock; DB=19 -> ~10.5 ms debounce
  cpu_board #(.DIV(23), .DB(19), .MEMFILE("riscvtest64.txt"))
    board (
      .clk         (CLOCK_50),
      .btn_reset   (~KEY[0]),
      .btn_step    (~KEY[1]),
      .run         (SW[9]),
      .sel         (SW[7:5]),
      .addr        (SW[4:0]),
      .value       (value),
      .hz          (hz),
      .memwrite_led(mw),
      .done_led    (done),
      .cpu_clk_led (cclk)
    );

  assign half = SW[8] ? value[31:16] : value[15:0];

  assign d0 = SW[10] ? value[3:0]   : half[3:0];
  assign d1 = SW[10] ? value[7:4]   : half[7:4];
  assign d2 = SW[10] ? value[11:8]  : half[11:8];
  assign d3 = SW[10] ? value[15:12] : half[15:12];
  assign d4 = SW[10] ? value[19:16] : hz[6:3];            // {ForwardAE, ForwardBE}
  assign d5 = SW[10] ? value[23:20] : {1'b0, SW[7:5]};    // sel
  assign d6 = SW[10] ? value[27:24] : SW[3:0];            // addr[3:0]
  assign d7 = SW[10] ? value[31:28] : {3'b0, SW[4]};      // addr[4]

  // hz = {ForwardAE[1:0], ForwardBE[1:0], FlushE, FlushD, StallD}
  assign LEDR = {8'b0, done, mw, cclk, hz[6:5], hz[4:3], hz[2], hz[1], hz[0]};
  assign LEDG = {SW[7:5], hz[2], hz[1], hz[0], mw, cclk, done};
`else
  wire [15:0] half;
  wire [9:0]  leds;
  wire        reset, step;

  debounce #(19) dbr (CLOCK_50, ~KEY[0], reset);
  debounce #(19) dbs (CLOCK_50, ~KEY[1], step);

 `ifdef LAB0
  lab0_demo d (SW[9:0], half, leds);
 `elsif LAB1
  lab1_demo d (step, reset, SW[9:0], half, leds);
 `elsif LAB2
  lab2_demo d (SW[9:0], half, leds);
 `elsif LAB3
  lab3_demo d (SW[9:0], half, leds);
 `else
  lab5_demo d (SW[9:0], half, leds);
 `endif

  assign {d3, d2, d1, d0} = half;
  assign d4 = 4'h0; assign d5 = 4'h0; assign d6 = 4'h0; assign d7 = 4'h0;
  assign LEDR = {8'b0, leds};
  assign LEDG = 9'b0;
`endif

  hex7seg h0 (d0, HEX0);
  hex7seg h1 (d1, HEX1);
  hex7seg h2 (d2, HEX2);
  hex7seg h3 (d3, HEX3);
  hex7seg h4 (d4, HEX4);
  hex7seg h5 (d5, HEX5);
  hex7seg h6 (d6, HEX6);
  hex7seg h7 (d7, HEX7);
endmodule
