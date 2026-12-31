`timescale 1ns/1ps
// lab2_ex3: Lab 2 Experiment 3 top-level for Terasic DE2-115
//   Compares gated D latch, async-reset DFF, sync-reset DFF, and 8-bit enabled register
//   KEY[0] = manual clock (press = rising edge), KEY[1] = active-low reset (rst_n)
module lab2_ex3 (/* verilator lint_off UNUSEDSIGNAL */
                 input         CLOCK_50,
                 input  [3:0]  KEY,
                 input  [17:0] SW,
                 /* verilator lint_on UNUSEDSIGNAL */
                 output [17:0] LEDR,
                 output [8:0]  LEDG,
                 output [6:0]  HEX0, HEX1, HEX2, HEX3,
                 output [6:0]  HEX4, HEX5, HEX6, HEX7);
  wire       clk   = ~KEY[0];
  wire       rst_n = KEY[1];
  wire       q_lat, q_async, q_sync;
  wire [7:0] q_reg;

  d_latch     u_lat   (.g(SW[1]), .d(SW[0]), .q(q_lat));
  dff_async   u_async (.clk(clk), .rst_n(rst_n), .d(SW[0]), .q(q_async));
  dff_sync    u_sync  (.clk(clk), .rst_n(rst_n), .d(SW[0]), .q(q_sync));
  reg_en #(8) u_reg   (.clk(clk), .rst_n(rst_n), .en(SW[2]), .d(SW[17:10]), .q(q_reg));

  assign LEDR = {q_reg, 7'b0, q_sync, q_async, q_lat};
  assign LEDG = {clk, 7'b0, ~rst_n};

  hex7seg h0 (.hex(q_reg[3:0]), .seg(HEX0));
  hex7seg h1 (.hex(q_reg[7:4]), .seg(HEX1));

  assign HEX2 = 7'h7F;
  assign HEX3 = 7'h7F;
  assign HEX4 = 7'h7F;
  assign HEX5 = 7'h7F;
  assign HEX6 = 7'h7F;
  assign HEX7 = 7'h7F;
endmodule
