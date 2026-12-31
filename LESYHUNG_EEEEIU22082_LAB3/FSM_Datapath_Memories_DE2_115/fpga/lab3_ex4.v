`timescale 1ns/1ps
// lab3_ex4: Lab 3 Experiment 4 top-level for Terasic DE2-115 (Synchronous ROM Message Scroller)
//   Scrolls "HELLO dSd LAb3 - 00022082   " across HEX7..HEX0 (STUDENT_ID = EEEEIU22082)
//   SW[1:0] = speed (1, 2, 4, 8 chars/s), SW[2] = pause, KEY[3] = rst_n, LEDR[4:0] = ROM address
module lab3_ex4 #(parameter integer CLK_HZ     = 50_000_000,
                  parameter [31:0]  STUDENT_ID = 32'h00022082)
                 (input         CLOCK_50,
                  /* verilator lint_off UNUSEDSIGNAL */
                  input  [3:0]  KEY,
                  input  [17:0] SW,
                  /* verilator lint_on UNUSEDSIGNAL */
                  output [17:0] LEDR,
                  output [8:0]  LEDG,
                  output [6:0]  HEX0, HEX1, HEX2, HEX3,
                  output [6:0]  HEX4, HEX5, HEX6, HEX7);
  wire        clk   = CLOCK_50;
  wire        rst_n = KEY[3];
  wire        t1, t2, t4, t8, tick;
  wire [55:0] d;
  wire [4:0]  a;

  tick_gen #(.N(CLK_HZ))     g1 (.clk(clk), .rst_n(rst_n), .tick(t1));
  tick_gen #(.N(CLK_HZ / 2)) g2 (.clk(clk), .rst_n(rst_n), .tick(t2));
  tick_gen #(.N(CLK_HZ / 4)) g4 (.clk(clk), .rst_n(rst_n), .tick(t4));
  tick_gen #(.N(CLK_HZ / 8)) g8 (.clk(clk), .rst_n(rst_n), .tick(t8));

  assign tick = (SW[1:0] == 2'd0) ? t1 :
                (SW[1:0] == 2'd1) ? t2 :
                (SW[1:0] == 2'd2) ? t4 : t8;

  scroller #(.LEN(5'd28), .STUDENT_ID(STUDENT_ID)) u_scroller (
    .clk(clk), .rst_n(rst_n), .step(tick & ~SW[2]), .disp(d), .addr_o(a)
  );

  assign {HEX7, HEX6, HEX5, HEX4, HEX3, HEX2, HEX1, HEX0} = d;
  assign LEDR = {13'b0, a};
  assign LEDG = {8'b0, SW[2]};
endmodule
