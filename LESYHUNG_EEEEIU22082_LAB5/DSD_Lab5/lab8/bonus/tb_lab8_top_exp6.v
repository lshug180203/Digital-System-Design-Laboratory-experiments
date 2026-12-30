`timescale 1ns/1ps
// tb_lab8_top_exp6: board top-level simulation with Experiment 6 modules and PROG1="test_ext.dat"
//   Verifies memfile.dat (PROG0) regression and test_ext.dat (PROG1: word 21 = 0x0000000F, word 22 = 0x000080F1)
module tb_lab8_top_exp6;
  reg         CLOCK_50 = 0;
  reg  [3:0]  KEY = 4'b1111;
  reg  [17:0] SW = 0;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer errors = 0, i;
  lab8_top #(.PROG0("memfile.dat"), .PROG1("test_ext.dat"), .N_SLOW(8), .N_FAST(2)) dut
    (.CLOCK_50(CLOCK_50), .KEY(KEY), .SW(SW), .LEDR(LEDR), .LEDG(LEDG),
     .HEX0(HEX0), .HEX1(HEX1), .HEX2(HEX2), .HEX3(HEX3), .HEX4(HEX4), .HEX5(HEX5), .HEX6(HEX6), .HEX7(HEX7));
  always #10 CLOCK_50 = ~CLOCK_50;
  task press(input integer k); begin
    KEY[k] = 0; repeat (5) @(posedge CLOCK_50); KEY[k] = 1; repeat (5) @(posedge CLOCK_50);
  end endtask
  task expect(input [8*32-1:0] what, input [31:0] got, input [31:0] exp); begin
    if (got !== exp) begin $display("ERROR %0s = %h, expected %h", what, got, exp); errors = errors + 1; end
    else $display("ok    %0s = %h", what, got);
  end endtask
  initial begin
    // 1) PROG0 = memfile.dat regression
    SW[12] = 0; press(1);
    SW[17] = 1; SW[16] = 1;
    for (i = 0; i < 400 && !LEDG[0]; i = i + 1) @(posedge CLOCK_50);
    expect("PROG0 PASS LED", LEDG[0], 1);
    SW[17] = 0; SW[15:13] = 3'd5; SW[10:5] = 6'd21; #1;
    expect("PROG0 mem word 21 (mem[84])", dut.show, 32'h00000007);

    // 2) PROG1 = test_ext.dat (Experiment 6 board verification)
    SW[12] = 1; press(1);
    SW[17] = 1; SW[16] = 1;
    for (i = 0; i < 600 && !LEDG[7]; i = i + 1) @(posedge CLOCK_50);
    expect("PROG1 halted LED (j end)", LEDG[7], 1);
    SW[17] = 0;
    SW[15:13] = 3'd4; SW[4:0] = 5'd8; #1;
    expect("PROG1 $t0 (R[8] ori zero-ext)", dut.show, 32'h00008001);
    SW[15:13] = 3'd4; SW[4:0] = 5'd9; #1;
    expect("PROG1 $t1 (R[9])", dut.show, 32'h000080F1);
    SW[15:13] = 3'd5; SW[10:5] = 6'd21; #1;
    expect("PROG1 word 21 (mem[84])", dut.show, 32'h0000000F);
    SW[15:13] = 3'd5; SW[10:5] = 6'd22; #1;
    expect("PROG1 word 22 (mem[88])", dut.show, 32'h000080F1);
    $display("lab8_top_exp6: %0d errors -> %s", errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
