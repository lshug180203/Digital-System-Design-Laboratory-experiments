`timescale 1ns/1ps
// lab3_ex1: Lab 3 Experiment 1 top-level for Terasic DE2-115 (Synchronizer & Edge Detector)
//   KEY[1]: counted once per press via key_pulse (HEX1..0) vs every clock while held (HEX7..4)
//   KEY[0]: clear both counters, KEY[3]: async active-low reset, LEDG[1:0] = {held, p_count}
module lab3_ex1 (input         CLOCK_50,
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
  /* verilator lint_off UNUSEDSIGNAL */
  wire        p_count, p_clear, held, unused_pressed;
  /* verilator lint_on UNUSEDSIGNAL */
  reg  [7:0]  presses;
  reg  [31:0] level_cnt;

  key_pulse u_key_count (.clk(clk), .rst_n(rst_n), .key_n(KEY[1]), .pulse(p_count), .pressed(held));
  key_pulse u_key_clear (.clk(clk), .rst_n(rst_n), .key_n(KEY[0]), .pulse(p_clear), .pressed(unused_pressed));

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      presses   <= 8'd0;
      level_cnt <= 32'd0;
    end else if (p_clear) begin
      presses   <= 8'd0;
      level_cnt <= 32'd0;
    end else begin
      if (p_count) presses   <= presses + 8'd1;
      if (held)    level_cnt <= level_cnt + 32'd1;
    end
  end

  assign LEDR = 18'b0;
  assign LEDG = {7'b0, held, p_count};

  hex7seg h0 (.hex(presses[3:0]),     .seg(HEX0));
  hex7seg h1 (.hex(presses[7:4]),     .seg(HEX1));
  hex7seg h4 (.hex(level_cnt[19:16]), .seg(HEX4));
  hex7seg h5 (.hex(level_cnt[23:20]), .seg(HEX5));
  hex7seg h6 (.hex(level_cnt[27:24]), .seg(HEX6));
  hex7seg h7 (.hex(level_cnt[31:28]), .seg(HEX7));

  assign HEX2 = 7'h7F;
  assign HEX3 = 7'h7F;
endmodule
