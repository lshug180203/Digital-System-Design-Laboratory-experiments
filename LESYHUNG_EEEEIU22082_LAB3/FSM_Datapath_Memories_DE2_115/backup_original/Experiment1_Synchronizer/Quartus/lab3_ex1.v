// DSD Lab 3 - Experiment 1: synchronizer and edge detector demonstration.
module lab3_ex1(input CLOCK_50, input [3:0] KEY, input [17:0] SW,
  output [17:0] LEDR, output [8:0] LEDG,
  output [6:0] HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7);
  wire clk = CLOCK_50;
  wire rst_n = KEY[3];
  wire p_count, p_clear, held, unused_pressed;
  reg [7:0] presses;
  reg [31:0] level_cnt;

  key_pulse u_key_count (.clk(clk), .rst_n(rst_n), .key_n(KEY[1]),
                         .pulse(p_count), .pressed(held));
  key_pulse u_key_clear (.clk(clk), .rst_n(rst_n), .key_n(KEY[0]),
                         .pulse(p_clear), .pressed(unused_pressed));

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      presses  <= 8'd0;
      level_cnt <= 32'd0;
    end else if (p_clear) begin
      presses  <= 8'd0;
      level_cnt <= 32'd0;
    end else begin
      if (p_count) presses <= presses + 8'd1;
      if (held)    level_cnt <= level_cnt + 32'd1;
    end
  end

  assign LEDR = 18'b0;
  assign LEDG = {7'b0, held, p_count};
  hex7seg u_hex0 (.hex(presses[3:0]), .seg(HEX0));
  hex7seg u_hex1 (.hex(presses[7:4]), .seg(HEX1));
  assign HEX2 = 7'h7F;
  assign HEX3 = 7'h7F;
  hex7seg u_hex4 (.hex(level_cnt[19:16]), .seg(HEX4));
  hex7seg u_hex5 (.hex(level_cnt[23:20]), .seg(HEX5));
  hex7seg u_hex6 (.hex(level_cnt[27:24]), .seg(HEX6));
  hex7seg u_hex7 (.hex(level_cnt[31:28]), .seg(HEX7));
endmodule
