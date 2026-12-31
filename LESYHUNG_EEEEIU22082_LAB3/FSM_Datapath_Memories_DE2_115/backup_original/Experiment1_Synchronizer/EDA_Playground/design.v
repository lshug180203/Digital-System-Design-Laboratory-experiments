// DSD Lab 3 common blocks: active-low HEX decoder and single-clock tick generator.
// Verilog-2001. CLOCK_50 is the only clock; all slow events are clock-enable pulses.
module hex7seg(input [3:0] hex, output reg [6:0] seg);
  always @(*) begin
    case (hex)
      4'h0: seg = 7'b1000000;
      4'h1: seg = 7'b1111001;
      4'h2: seg = 7'b0100100;
      4'h3: seg = 7'b0110000;
      4'h4: seg = 7'b0011001;
      4'h5: seg = 7'b0010010;
      4'h6: seg = 7'b0000010;
      4'h7: seg = 7'b1111000;
      4'h8: seg = 7'b0000000;
      4'h9: seg = 7'b0010000;
      4'hA: seg = 7'b0001000;
      4'hB: seg = 7'b0000011;
      4'hC: seg = 7'b1000110;
      4'hD: seg = 7'b0100001;
      4'hE: seg = 7'b0000110;
      4'hF: seg = 7'b0001110;
      default: seg = 7'b1111111;
    endcase
  end
endmodule

module tick_gen #(parameter integer N = 50000000)
  (input clk, input rst_n, output reg tick);
  reg [31:0] count;
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      count <= 32'd0;
      tick  <= 1'b0;
    end else if (N <= 1) begin
      count <= 32'd0;
      tick  <= 1'b1;
    end else if (count == N-1) begin
      count <= 32'd0;
      tick  <= 1'b1;
    end else begin
      count <= count + 32'd1;
      tick  <= 1'b0;
    end
  end
endmodule

// Two-flop synchronizer plus falling-edge detector for active-low KEY inputs.
// Reset value 1 represents the released button.
module key_pulse(input clk, input rst_n, input key_n,
                 output pulse, output pressed);
  reg s1, s2, s3;
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      s1 <= 1'b1;
      s2 <= 1'b1;
      s3 <= 1'b1;
    end else begin
      s1 <= key_n;
      s2 <= s1;
      s3 <= s2;
    end
  end
  assign pressed = ~s2;
  assign pulse   = s3 & ~s2;
endmodule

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
