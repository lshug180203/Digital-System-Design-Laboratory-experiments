`timescale 1ns/1ps
// tb_lab2_ex4: DE2-115 board-level testbench for Lab 2 Experiment 4 (MM:SS Stopwatch)
module tb_lab2_ex4;
  reg         clk = 1'b0;
  reg  [3:0]  KEY;
  reg  [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer     errors = 0;

  always #5 clk = ~clk;

  lab2_ex4 #(.CLK_HZ(1000)) dut (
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
        default:    digit = 4'hX;
      endcase
    end
  endfunction

  task cycles(input integer n);
    integer k;
    begin
      for (k = 0; k < n; k = k + 1) @(posedge clk);
      #1;
    end
  endtask

  initial begin
    $dumpfile("lab2_ex4.vcd");
    $dumpvars(0, tb_lab2_ex4);
    KEY = 4'hF; SW = 18'd0;
    KEY[3] = 1'b0; #12; KEY[3] = 1'b1;

    // Verify default STUDENT_ID = 2082 on HEX7..HEX4
    if ({digit(HEX7), digit(HEX6), digit(HEX5), digit(HEX4)} !== 16'h2082) begin
      $display("ERROR Student ID on HEX7..4: got %h%h%h%h",
               digit(HEX7), digit(HEX6), digit(HEX5), digit(HEX4));
      errors = errors + 1;
    end

    // Fast mode (N = 1000 / 100 = 10 clocks per tick): 60 ticks = 600 clocks -> 01:00
    SW[0] = 1'b1; SW[17] = 1'b1;
    cycles(601);
    if ({digit(HEX3), digit(HEX2), digit(HEX1), digit(HEX0)} !== 16'h0100) begin
      $display("ERROR 60 ticks -> %h%h:%h%h", digit(HEX3), digit(HEX2), digit(HEX1), digit(HEX0));
      errors = errors + 1;
    end

    // Pause holds 01:00
    SW[0] = 1'b0; cycles(150);
    if ({digit(HEX3), digit(HEX2), digit(HEX1), digit(HEX0)} !== 16'h0100) errors = errors + 1;

    // Sync clear resets to 00:00
    KEY[0] = 1'b0; cycles(1); KEY[0] = 1'b1;
    if ({digit(HEX3), digit(HEX2), digit(HEX1), digit(HEX0)} !== 16'h0000) errors = errors + 1;

    // Full 59:59 -> 00:00 wrap (3599 ticks -> 59:59, +1 tick -> 00:00)
    KEY[3] = 1'b0; #2; KEY[3] = 1'b1; SW[0] = 1'b1; SW[17] = 1'b1;
    cycles(35991);
    if ({digit(HEX3), digit(HEX2), digit(HEX1), digit(HEX0)} !== 16'h5959) begin
      $display("ERROR expected 59:59 before wrap, got %h%h:%h%h",
               digit(HEX3), digit(HEX2), digit(HEX1), digit(HEX0));
      errors = errors + 1;
    end
    cycles(10);
    if ({digit(HEX3), digit(HEX2), digit(HEX1), digit(HEX0)} !== 16'h0000) errors = errors + 1;

    $display("tb_lab2_ex4: MM:SS stopwatch + 59:59->00:00 wrap + ID 2082 verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
