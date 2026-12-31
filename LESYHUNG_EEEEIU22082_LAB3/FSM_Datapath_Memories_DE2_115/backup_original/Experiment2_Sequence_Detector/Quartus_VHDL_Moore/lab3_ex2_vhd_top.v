// Alternate top level for the mixed Verilog/VHDL version of Experiment 2.
module lab3_ex2_vhd_top(input CLOCK_50, input [3:0] KEY, input [17:0] SW,
  output [17:0] LEDR, output [8:0] LEDG,
  output [6:0] HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7);
  wire clk = CLOCK_50, rst_n = KEY[3];
  wire step, held, z_moore, z_mealy;
  wire [2:0] st_moore;
  wire [1:0] st_mealy;
  reg [7:0] history, hits;
  key_pulse u_step (.clk(clk), .rst_n(rst_n), .key_n(KEY[1]), .pulse(step), .pressed(held));
  seq1011_moore_vhd u_moore (.clk(clk), .rst_n(rst_n), .en(step), .x(SW[0]), .z(z_moore), .state(st_moore));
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
