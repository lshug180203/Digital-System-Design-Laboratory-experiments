`timescale 1ns/1ps
// tb_lab3_ex1: DE2-115 board-level testbench for Lab 3 Experiment 1
module tb_lab3_ex1;
  reg         CLOCK_50 = 1'b0;
  reg  [3:0]  KEY;
  reg  [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer     i, errors = 0;

  always #10 CLOCK_50 = ~CLOCK_50;

  lab3_ex1 dut (
    .CLOCK_50(CLOCK_50), .KEY(KEY), .SW(SW), .LEDR(LEDR), .LEDG(LEDG),
    .HEX0(HEX0), .HEX1(HEX1), .HEX2(HEX2), .HEX3(HEX3),
    .HEX4(HEX4), .HEX5(HEX5), .HEX6(HEX6), .HEX7(HEX7)
  );

  task press_key1(input integer hold_clks);
    begin
      @(negedge CLOCK_50); KEY[1] = 1'b0;
      repeat (hold_clks) @(negedge CLOCK_50);
      KEY[1] = 1'b1;
      repeat (5) @(negedge CLOCK_50);
    end
  endtask

  task press_key0;
    begin
      @(negedge CLOCK_50); KEY[0] = 1'b0;
      repeat (5) @(negedge CLOCK_50);
      KEY[0] = 1'b1;
      repeat (5) @(negedge CLOCK_50);
    end
  endtask

  initial begin
    $dumpfile("lab3_ex1.vcd");
    $dumpvars(0, tb_lab3_ex1);
    KEY = 4'b0111; SW = 18'd0;
    repeat (4) @(posedge CLOCK_50);
    KEY[3] = 1'b1;
    repeat (4) @(posedge CLOCK_50);

    // 5 presses of varying duration -> presses must equal 5, while level_cnt accumulates every held clock
    press_key1(4);
    press_key1(8);
    press_key1(3);
    press_key1(10);
    press_key1(6);
    if (dut.presses !== 8'd5) begin
      $display("ERROR expected 5 presses, got %0d", dut.presses);
      errors = errors + 1;
    end
    if (dut.level_cnt !== 32'd31) begin
      $display("ERROR expected level_cnt=31, got %0d", dut.level_cnt);
      errors = errors + 1;
    end

    // Synchronous clear via KEY[0] clears both counters
    press_key0();
    if (dut.presses !== 8'd0 || dut.level_cnt !== 32'd0) errors = errors + 1;

    $display("tb_lab3_ex1: 5 presses vs 31 held clocks & clear verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    #20 $finish;
  end
endmodule
