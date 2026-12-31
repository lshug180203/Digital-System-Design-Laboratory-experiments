`timescale 1ns/1ps
// tb_lab2_ex5: DE2-115 board-level testbench for Lab 2 Experiment 5 (Knight Rider & LFSR)
module tb_lab2_ex5;
  reg         clk = 1'b0;
  reg  [3:0]  KEY;
  reg  [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer     i, errors = 0;

  always #5 clk = ~clk;

  lab2_ex5 #(.CLK_HZ(40)) dut (
    .CLOCK_50(clk), .KEY(KEY), .SW(SW), .LEDR(LEDR), .LEDG(LEDG),
    .HEX0(HEX0), .HEX1(HEX1), .HEX2(HEX2), .HEX3(HEX3),
    .HEX4(HEX4), .HEX5(HEX5), .HEX6(HEX6), .HEX7(HEX7)
  );

  function [3:0] digit(input [6:0] seg);
    begin
      case (seg)
        7'b1000000: digit = 4'h0; 7'b1111001: digit = 4'h1;
        7'b0100100: digit = 4'h2; 7'b0110000: digit = 4'h3;
        7'b0011001: digit = 4'h4; 7'b0010010: digit = 4'h5;
        7'b0000010: digit = 4'h6; 7'b1111000: digit = 4'h7;
        7'b0000000: digit = 4'h8; 7'b0010000: digit = 4'h9;
        7'b0001000: digit = 4'hA; 7'b0000011: digit = 4'hB;
        7'b1000110: digit = 4'hC; 7'b0100001: digit = 4'hD;
        7'b0000110: digit = 4'hE; 7'b0001110: digit = 4'hF;
        default:    digit = 4'hX;
      endcase
    end
  endfunction

  initial begin
    $dumpfile("lab2_ex5.vcd");
    $dumpvars(0, tb_lab2_ex5);
    KEY = 4'hF; SW = 18'd0;
    SW[1:0] = 2'b11; // fastest Knight Rider speed (40 / 20 = 2 clocks/step)
    SW[2]   = 1'b1;  // LFSR run (40 / 5 = 8 clocks/step)

    KEY[3] = 1'b0; #12; KEY[3] = 1'b1; #1;
    if (LEDR !== 18'h00001 || {digit(HEX1), digit(HEX0)} !== 8'h01) errors = errors + 1;

    // Step 36 Knight Rider ticks (72 + 1 = 73 clocks): goes 0 -> 17 -> 0 -> 2, while LFSR advances 9 steps!
    for (i = 0; i < 73; i = i + 1) @(posedge clk);
    #1;
    if (LEDR !== 18'h00004) begin
      $display("ERROR Knight Rider bounce position: LEDR=%h", LEDR);
      errors = errors + 1;
    end
    // After 9 steps from 0x01: 01->02->04->08->11->23->47->8E->1C->38
    if ({digit(HEX1), digit(HEX0)} !== 8'h38) begin
      $display("ERROR LFSR after 9 ticks: got %h%h (exp 38)", digit(HEX1), digit(HEX0));
      errors = errors + 1;
    end

    // Test zero-seed guard (SW[17:10]=0x00, press KEY[1]) -> must load 0x01
    SW[2] = 1'b0; SW[17:10] = 8'h00; KEY[1] = 1'b0;
    @(posedge clk); #1; KEY[1] = 1'b1;
    if ({digit(HEX1), digit(HEX0)} !== 8'h01) errors = errors + 1;

    // Test seed load 0xB8 -> HEX5..4=B8 and HEX1..0=B8
    SW[17:10] = 8'hB8; KEY[1] = 1'b0;
    @(posedge clk); #1; KEY[1] = 1'b1;
    if ({digit(HEX1), digit(HEX0)} !== 8'hB8 || {digit(HEX5), digit(HEX4)} !== 8'hB8)
      errors = errors + 1;

    $display("tb_lab2_ex5: DE2-115 Knight Rider & LFSR board wrapper verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
