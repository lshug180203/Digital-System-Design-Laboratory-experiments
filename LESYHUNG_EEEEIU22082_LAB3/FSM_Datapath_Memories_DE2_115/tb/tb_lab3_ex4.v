`timescale 1ns/1ps
// tb_lab3_ex4: DE2-115 board-level testbench for Lab 3 Experiment 4 (ROM Message Scroller)
//   Verifies default STUDENT_ID = 32'h00022082 ("HELLO dSd LAb3 - 00022082   ") + pause/resume
module tb_lab3_ex4;
  reg         CLOCK_50 = 1'b0;
  reg  [3:0]  KEY;
  reg  [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  reg  [4:0]  saved_addr;
  integer     timeout, errors = 0;

  always #10 CLOCK_50 = ~CLOCK_50;

  lab3_ex4 #(.CLK_HZ(64)) dut (
    .CLOCK_50(CLOCK_50), .KEY(KEY), .SW(SW), .LEDR(LEDR), .LEDG(LEDG),
    .HEX0(HEX0), .HEX1(HEX1), .HEX2(HEX2), .HEX3(HEX3),
    .HEX4(HEX4), .HEX5(HEX5), .HEX6(HEX6), .HEX7(HEX7)
  );

  initial begin
    $dumpfile("lab3_ex4.vcd");
    $dumpvars(0, tb_lab3_ex4);
    KEY = 4'b0111; SW = 18'd0; SW[1:0] = 2'b11; // 64/8 = 8 clocks per character
    repeat (4) @(posedge CLOCK_50); KEY[3] = 1'b1;

    // Wait for 5 characters -> HEX4..HEX0 = "HELLO"
    timeout = 0;
    while (dut.a !== 5'd5 && timeout < 200) begin @(posedge CLOCK_50); timeout = timeout + 1; end
    if ({HEX4, HEX3, HEX2, HEX1, HEX0} !==
        {7'b0001001, 7'b0000110, 7'b1000111, 7'b1000111, 7'b1000000}) begin
      $display("ERROR HELLO window on HEX4..0");
      errors = errors + 1;
    end

    // Test pause (SW[2] = 1)
    saved_addr = dut.a; SW[2] = 1'b1;
    repeat (30) @(posedge CLOCK_50);
    if (dut.a !== saved_addr || LEDG[0] !== 1'b1) errors = errors + 1;

    // Resume (SW[2] = 0) through Student ID "00022082" (addr reaches 25) and wrap 27 -> 0
    SW[2] = 1'b0;
    timeout = 0;
    while (dut.a !== 5'd25 && timeout < 400) begin @(posedge CLOCK_50); timeout = timeout + 1; end
    if ({HEX7, HEX6, HEX5, HEX4, HEX3, HEX2, HEX1, HEX0} !==
        {7'b1000000, 7'b1000000, 7'b1000000, 7'b0100100,
         7'b0100100, 7'b1000000, 7'b0000000, 7'b0100100}) begin
      $display("ERROR Student ID 00022082 on HEX7..0");
      errors = errors + 1;
    end

    timeout = 0;
    while (dut.a !== 5'd0 && timeout < 100) begin @(posedge CLOCK_50); timeout = timeout + 1; end
    if (dut.a !== 5'd0) errors = errors + 1;

    $display("tb_lab3_ex4: HELLO + Student ID 00022082 + pause/resume + wrap verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    #20 $finish;
  end
endmodule
