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

// DSD Lab 3 - Experiment 2: overlapping sequence detector 1011.
module seq1011_moore(input clk, input rst_n, input en, input x,
                     output z, output [2:0] state);
  localparam S0=3'd0, S1=3'd1, S2=3'd2, S3=3'd3, S4=3'd4;
  reg [2:0] st, nx;
  always @(posedge clk or negedge rst_n)
    if (!rst_n) st <= S0;
    else if (en) st <= nx;
  always @(*) begin
    nx = st;
    case (st)
      S0: nx = x ? S1 : S0;
      S1: nx = x ? S1 : S2;
      S2: nx = x ? S3 : S0;
      S3: nx = x ? S4 : S2;
      S4: nx = x ? S1 : S2;
      default: nx = S0;
    endcase
  end
  assign z = (st == S4);
  assign state = st;
endmodule

module seq1011_mealy(input clk, input rst_n, input en, input x,
                     output z, output [1:0] state);
  localparam S0=2'd0, S1=2'd1, S2=2'd2, S3=2'd3;
  reg [1:0] st, nx;
  always @(posedge clk or negedge rst_n)
    if (!rst_n) st <= S0;
    else if (en) st <= nx;
  always @(*) begin
    nx = st;
    case (st)
      S0: nx = x ? S1 : S0;
      S1: nx = x ? S1 : S2;
      S2: nx = x ? S3 : S0;
      S3: nx = x ? S1 : S2;
      default: nx = S0;
    endcase
  end
  assign z = (st == S3) && x;
  assign state = st;
endmodule

module lab3_ex2(input CLOCK_50, input [3:0] KEY, input [17:0] SW,
  output [17:0] LEDR, output [8:0] LEDG,
  output [6:0] HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7);
  wire clk = CLOCK_50, rst_n = KEY[3];
  wire step, held, z_moore, z_mealy;
  wire [2:0] st_moore;
  wire [1:0] st_mealy;
  reg [7:0] history, hits;
  key_pulse u_step (.clk(clk), .rst_n(rst_n), .key_n(KEY[1]), .pulse(step), .pressed(held));
  seq1011_moore u_moore (.clk(clk), .rst_n(rst_n), .en(step), .x(SW[0]), .z(z_moore), .state(st_moore));
  seq1011_mealy u_mealy (.clk(clk), .rst_n(rst_n), .en(step), .x(SW[0]), .z(z_mealy), .state(st_mealy));
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin history <= 8'd0; hits <= 8'd0; end
    else if (step) begin
      history <= {history[6:0], SW[0]};
      if (st_moore == 3'd3 && SW[0]) hits <= hits + 8'd1;
    end
  end
  assign LEDR = {10'b0, history};
  assign LEDG = {7'b0, z_mealy, z_moore};
  hex7seg u_hex0 (.hex({1'b0, st_moore}), .seg(HEX0));
  assign HEX1 = 7'h7F;
  hex7seg u_hex2 (.hex({2'b0, st_mealy}), .seg(HEX2));
  assign HEX3 = 7'h7F;
  hex7seg u_hex4 (.hex(hits[3:0]), .seg(HEX4));
  hex7seg u_hex5 (.hex(hits[7:4]), .seg(HEX5));
  assign HEX6 = 7'h7F;
  assign HEX7 = 7'h7F;
endmodule
