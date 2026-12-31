`timescale 1ns/1ps
// lab2_ex2: Lab 2 Experiment 2 top-level for Terasic DE2-115 (4-bit ALU with N, V, C, Z flags)
//   A = SW[3:0] (HEX6), B = SW[7:4] (HEX4), op = SW[10:8] (HEX2), Y (HEX0), LEDG[3:0] = {N,V,C,Z}
module lab2_ex2 (/* verilator lint_off UNUSEDSIGNAL */
                 input         CLOCK_50,
                 input  [3:0]  KEY,
                 input  [17:0] SW,
                 /* verilator lint_on UNUSEDSIGNAL */
                 output [17:0] LEDR,
                 output [8:0]  LEDG,
                 output [6:0]  HEX0, HEX1, HEX2, HEX3,
                 output [6:0]  HEX4, HEX5, HEX6, HEX7);
  wire [3:0] a  = SW[3:0];
  wire [3:0] b  = SW[7:4];
  wire [2:0] op = SW[10:8];
  wire [3:0] y;
  wire       c, v, z, n;

  alu4 u_alu (.a(a), .b(b), .op(op), .y(y), .c(c), .v(v), .z(z), .n(n));

  assign LEDR = {7'b0, SW[10:0]};
  assign LEDG = {5'b0, n, v, c, z};

  hex7seg h0 (.hex(y),          .seg(HEX0));
  hex7seg h2 (.hex({1'b0, op}), .seg(HEX2));
  hex7seg h4 (.hex(b),          .seg(HEX4));
  hex7seg h6 (.hex(a),          .seg(HEX6));

  assign HEX1 = 7'h7F;
  assign HEX3 = 7'h7F;
  assign HEX5 = 7'h7F;
  assign HEX7 = 7'h7F;
endmodule
