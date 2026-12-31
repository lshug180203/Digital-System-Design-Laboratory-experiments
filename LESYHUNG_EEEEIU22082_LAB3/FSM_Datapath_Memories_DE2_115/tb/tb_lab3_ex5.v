`timescale 1ns/1ps
// tb_lab3_ex5: DE2-115 board-level testbench for Lab 3 Experiment 5 (16x8 RAM Recorder/Player)
module tb_lab3_ex5;
  reg         CLOCK_50 = 1'b0;
  reg  [3:0]  KEY;
  reg  [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer     i, errors = 0;

  always #10 CLOCK_50 = ~CLOCK_50;

  lab3_ex5 #(.CLK_HZ(32)) dut (
    .CLOCK_50(CLOCK_50), .KEY(KEY), .SW(SW), .LEDR(LEDR), .LEDG(LEDG),
    .HEX0(HEX0), .HEX1(HEX1), .HEX2(HEX2), .HEX3(HEX3),
    .HEX4(HEX4), .HEX5(HEX5), .HEX6(HEX6), .HEX7(HEX7)
  );

  task record_value(input [7:0] value);
    begin
      SW[7:0] = value;
      repeat (2) @(negedge CLOCK_50);
      KEY[1] = 1'b0;
      repeat (4) @(negedge CLOCK_50);
      KEY[1] = 1'b1;
      repeat (6) @(negedge CLOCK_50);
    end
  endtask

  task key0_clear;
    begin
      @(negedge CLOCK_50); KEY[0] = 1'b0;
      repeat (4) @(negedge CLOCK_50);
      KEY[0] = 1'b1;
      repeat (6) @(negedge CLOCK_50);
    end
  endtask

  initial begin
    $dumpfile("lab3_ex5.vcd");
    $dumpvars(0, tb_lab3_ex5);
    KEY = 4'b0111; SW = 18'd0;
    repeat (4) @(posedge CLOCK_50); KEY[3] = 1'b1;

    // 1. Record 3C, A5, 81 (Manual Step 2)
    record_value(8'h3C);
    record_value(8'hA5);
    record_value(8'h81);
    if (dut.len !== 5'd3 || dut.addr !== 4'd3) errors = errors + 1;

    // 2. Switch to PLAY (SW[17]=1) and verify looping playback 3C -> A5 -> 81 -> 3C
    SW[17] = 1'b1; repeat (4) @(posedge CLOCK_50);
    if (dut.st !== 2'd2 || LEDG[1] !== 1'b1) errors = errors + 1;
    i = 0; while (!(dut.addr == 4'd0 && dut.q == 8'h3C) && i < 80) begin @(posedge CLOCK_50); i = i + 1; end
    if (dut.q !== 8'h3C) errors = errors + 1;
    i = 0; while (!(dut.addr == 4'd1 && dut.q == 8'hA5) && i < 80) begin @(posedge CLOCK_50); i = i + 1; end
    if (dut.q !== 8'hA5) errors = errors + 1;
    i = 0; while (!(dut.addr == 4'd2 && dut.q == 8'h81) && i < 80) begin @(posedge CLOCK_50); i = i + 1; end
    if (dut.q !== 8'h81) errors = errors + 1;
    i = 0; while (!(dut.addr == 4'd0 && dut.q == 8'h3C) && i < 80) begin @(posedge CLOCK_50); i = i + 1; end
    if (dut.q !== 8'h3C) errors = errors + 1;

    // 3. Append 0F, then fill to 16 words and check LEDG[2] full protection
    SW[17] = 1'b0; repeat (4) @(posedge CLOCK_50);
    record_value(8'h0F);
    if (dut.len !== 5'd4) errors = errors + 1;
    for (i = 4; i < 16; i = i + 1) record_value(i[7:0]);
    if (dut.len !== 5'd16 || LEDG[2] !== 1'b1) errors = errors + 1;
    record_value(8'hEE);
    if (dut.len !== 5'd16) errors = errors + 1;

    // 4. Clear and verify PLAY cannot be entered when len == 0
    key0_clear();
    if (dut.len !== 5'd0 || dut.st !== 2'd0) errors = errors + 1;
    SW[17] = 1'b1; repeat (6) @(posedge CLOCK_50);
    if (dut.st !== 2'd0 || LEDG[0] !== 1'b1) errors = errors + 1;

    $display("tb_lab3_ex5: record, loop playback, append, full=16, and empty-play guard verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    #20 $finish;
  end
endmodule
