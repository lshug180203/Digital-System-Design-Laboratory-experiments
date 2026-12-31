`timescale 1ns/1ps
// lab2_ex5: Lab 2 Experiment 5 top-level for Terasic DE2-115 (Knight Rider & 8-bit LFSR)
//   SW[1:0] = Knight Rider speed (2, 5, 10, 20 Hz), LEDR[17:0] = bouncing bar
//   SW[2] = LFSR run (5 Hz), SW[17:10] = seed (HEX5..4), KEY[1] = load seed, HEX1..0 = LFSR value
module lab2_ex5 #(parameter integer CLK_HZ = 50_000_000)
                 (input         CLOCK_50,
                  /* verilator lint_off UNUSEDSIGNAL */
                  input  [3:0]  KEY,
                  input  [17:0] SW,
                  /* verilator lint_on UNUSEDSIGNAL */
                  output [17:0] LEDR,
                  output [8:0]  LEDG,
                  output [6:0]  HEX0, HEX1, HEX2, HEX3,
                  output [6:0]  HEX4, HEX5, HEX6, HEX7);
  wire       clk   = CLOCK_50;
  wire       rst_n = KEY[3];
  wire       t2, t5, t10, t20, tick;
  wire [7:0] rnd;

  tick_gen #(.N(CLK_HZ / 2))  g2  (.clk(clk), .rst_n(rst_n), .tick(t2));
  tick_gen #(.N(CLK_HZ / 5))  g5  (.clk(clk), .rst_n(rst_n), .tick(t5));
  tick_gen #(.N(CLK_HZ / 10)) g10 (.clk(clk), .rst_n(rst_n), .tick(t10));
  tick_gen #(.N(CLK_HZ / 20)) g20 (.clk(clk), .rst_n(rst_n), .tick(t20));

  assign tick = (SW[1:0] == 2'd0) ? t2  :
                (SW[1:0] == 2'd1) ? t5  :
                (SW[1:0] == 2'd2) ? t10 : t20;

  knight_rider #(18) u_kr  (.clk(clk), .rst_n(rst_n), .en(tick), .q(LEDR));
  lfsr8              u_rnd (.clk(clk), .rst_n(rst_n), .en(t5 & SW[2]),
                            .load(~KEY[1]), .seed(SW[17:10]), .q(rnd));

  assign LEDG = {8'b0, SW[2]};

  hex7seg h0 (.hex(rnd[3:0]),  .seg(HEX0));
  hex7seg h1 (.hex(rnd[7:4]),  .seg(HEX1));
  hex7seg h4 (.hex(SW[13:10]), .seg(HEX4));
  hex7seg h5 (.hex(SW[17:14]), .seg(HEX5));

  assign HEX2 = 7'h7F;
  assign HEX3 = 7'h7F;
  assign HEX6 = 7'h7F;
  assign HEX7 = 7'h7F;
endmodule
