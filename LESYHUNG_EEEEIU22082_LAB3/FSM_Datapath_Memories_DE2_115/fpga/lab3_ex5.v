`timescale 1ns/1ps
// lab3_ex5: Lab 3 Experiment 5 top-level for Terasic DE2-115 (16x8 M9K RAM Pattern Recorder/Player)
//   SW[7:0] = data to record, SW[17] = mode (0=REC, 1=PLAY), KEY[1] = store, KEY[0] = clear
//   HEX1..0 = RAM dout, HEX5..4 = addr, HEX7..6 = len, LEDG[2:0] = {full, PLAY, REC}
module lab3_ex5 #(parameter integer CLK_HZ = 50_000_000)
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
  wire       tick, store, clear, held1, held0, we;
  /* verilator lint_on UNUSEDSIGNAL */
  wire [3:0] addr;
  wire [4:0] len;
  wire [1:0] st;
  wire [7:0] q;

  tick_gen  #(.N(CLK_HZ / 2)) u_tick  (.clk(clk), .rst_n(rst_n), .tick(tick));
  key_pulse                   u_store (.clk(clk), .rst_n(rst_n), .key_n(KEY[1]), .pulse(store), .pressed(held1));
  key_pulse                   u_clear (.clk(clk), .rst_n(rst_n), .key_n(KEY[0]), .pulse(clear), .pressed(held0));

  recorder u_recorder (
    .clk(clk), .rst_n(rst_n), .mode(SW[17]), .store(store), .clear(clear),
    .tick(tick), .we(we), .addr(addr), .len(len), .state(st)
  );
  ram16x8 u_ram (.clk(clk), .we(we), .addr(addr), .din(SW[7:0]), .dout(q));

  assign LEDR = {10'b0, (st == 2'd2) ? q : SW[7:0]};
  assign LEDG = {6'b0, (len == 5'd16), (st == 2'd2), (st != 2'd2)};

  hex7seg h0 (.hex(q[3:0]),          .seg(HEX0));
  hex7seg h1 (.hex(q[7:4]),          .seg(HEX1));
  hex7seg h4 (.hex(addr),            .seg(HEX4));
  hex7seg h5 (.hex(4'd0),            .seg(HEX5));
  hex7seg h6 (.hex(len[3:0]),        .seg(HEX6));
  hex7seg h7 (.hex({3'b0, len[4]}),  .seg(HEX7));

  assign HEX2 = 7'h7F;
  assign HEX3 = 7'h7F;
endmodule
