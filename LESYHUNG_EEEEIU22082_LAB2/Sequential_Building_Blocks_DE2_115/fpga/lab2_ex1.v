`timescale 1ns/1ps
// lab2_ex1: Lab 2 Experiment 1 top-level for Terasic DE2-115 (Cyclone IV E EP4CE115F29C7)
//   HEX3..HEX0 display SW[15:0]; HEX7..HEX4 display STUDENT_ID (2082 for EEEEIU22082);
//   SW[17] = 1 blanks HEX3..HEX0; LEDR[17:0] monitors SW[17:0]
module lab2_ex1 #(parameter [15:0] STUDENT_ID = 16'h2082)
                 (/* verilator lint_off UNUSEDSIGNAL */
                  input         CLOCK_50,
                  input  [3:0]  KEY,
                  input  [17:0] SW,
                  /* verilator lint_on UNUSEDSIGNAL */
                  output [17:0] LEDR,
                  output [8:0]  LEDG,
                  output [6:0]  HEX0, HEX1, HEX2, HEX3,
                  output [6:0]  HEX4, HEX5, HEX6, HEX7);
  wire [6:0] s0, s1, s2, s3;

  assign LEDR = SW;
  assign LEDG = 9'b0;

  hex7seg h0 (.hex(SW[3:0]),          .seg(s0));
  hex7seg h1 (.hex(SW[7:4]),          .seg(s1));
  hex7seg h2 (.hex(SW[11:8]),         .seg(s2));
  hex7seg h3 (.hex(SW[15:12]),        .seg(s3));

  hex7seg h4 (.hex(STUDENT_ID[3:0]),   .seg(HEX4));
  hex7seg h5 (.hex(STUDENT_ID[7:4]),   .seg(HEX5));
  hex7seg h6 (.hex(STUDENT_ID[11:8]),  .seg(HEX6));
  hex7seg h7 (.hex(STUDENT_ID[15:12]), .seg(HEX7));

  assign HEX0 = SW[17] ? 7'b1111111 : s0;
  assign HEX1 = SW[17] ? 7'b1111111 : s1;
  assign HEX2 = SW[17] ? 7'b1111111 : s2;
  assign HEX3 = SW[17] ? 7'b1111111 : s3;
endmodule
