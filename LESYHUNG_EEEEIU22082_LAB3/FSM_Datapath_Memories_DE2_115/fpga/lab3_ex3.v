`timescale 1ns/1ps
// lab3_ex3: Lab 3 Experiment 3 top-level for Terasic DE2-115 (Traffic-Light Controller + Datapath)
//   NS: LEDR[17] Red, LEDR[16] Yellow, LEDG[7] Green | EW: LEDR[1] Red, LEDR[0] Yellow, LEDG[0] Green
//   KEY[1] = pedestrian request (LEDG[4]), SW[17] = x10 fast mode, HEX0 = seconds left, HEX4 = state
module lab3_ex3 #(parameter integer CLK_HZ = 50_000_000)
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
  /* verilator lint_off UNUSEDSIGNAL */
  wire       t1, t10, tick, ped, held, load, dec, last, req;
  /* verilator lint_on UNUSEDSIGNAL */
  wire [3:0] t, load_val;
  wire [2:0] ns, ew, st;

  tick_gen #(.N(CLK_HZ))      g1    (.clk(clk), .rst_n(rst_n), .tick(t1));
  tick_gen #(.N(CLK_HZ / 10)) g10   (.clk(clk), .rst_n(rst_n), .tick(t10));
  assign tick = SW[17] ? t10 : t1;

  key_pulse u_ped   (.clk(clk), .rst_n(rst_n), .key_n(KEY[1]), .pulse(ped), .pressed(held));
  tl_timer  u_timer (.clk(clk), .rst_n(rst_n), .load(load), .load_val(load_val), .dec(dec), .t(t), .last(last));
  tl_fsm    u_fsm   (.clk(clk), .rst_n(rst_n), .tick(tick), .ped(ped), .t(t), .last(last),
                     .load(load), .load_val(load_val), .dec(dec),
                     .ns(ns), .ew(ew), .state(st), .req(req));

  assign LEDR = {ns[2], ns[1], 14'b0, ew[2], ew[1]};
  assign LEDG = {1'b0, ns[0], 2'b0, req, 3'b0, ew[0]};

  hex7seg h0 (.hex(t),          .seg(HEX0));
  hex7seg h4 (.hex({1'b0, st}), .seg(HEX4));

  assign HEX1 = 7'h7F;
  assign HEX2 = 7'h7F;
  assign HEX3 = 7'h7F;
  assign HEX5 = 7'h7F;
  assign HEX6 = 7'h7F;
  assign HEX7 = 7'h7F;
endmodule
