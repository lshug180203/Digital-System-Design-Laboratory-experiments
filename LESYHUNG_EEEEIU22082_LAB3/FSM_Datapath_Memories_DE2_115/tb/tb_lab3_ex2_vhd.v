`timescale 1ns/1ps
// tb_lab3_ex2_vhd: Mixed-Language (Verilog lab3_ex2_vhd_top + VHDL seq1011_moore_vhd) testbench
module tb_lab3_ex2_vhd;
  reg         CLOCK_50 = 1'b0;
  reg  [3:0]  KEY;
  reg  [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer     errors = 0;

  always #10 CLOCK_50 = ~CLOCK_50;

  lab3_ex2_vhd_top dut (
    .CLOCK_50(CLOCK_50), .KEY(KEY), .SW(SW), .LEDR(LEDR), .LEDG(LEDG),
    .HEX0(HEX0), .HEX1(HEX1), .HEX2(HEX2), .HEX3(HEX3),
    .HEX4(HEX4), .HEX5(HEX5), .HEX6(HEX6), .HEX7(HEX7)
  );

  task step_bit(input xval, input [2:0] exp_m, input [1:0] exp_y, input exp_mealy_z);
    begin
      SW[0] = xval; #2;
      if (LEDG[1] !== exp_mealy_z) errors = errors + 1;
      @(negedge CLOCK_50); KEY[1] = 1'b0;
      repeat (4) @(negedge CLOCK_50);
      KEY[1] = 1'b1;
      repeat (4) @(negedge CLOCK_50);
      if (dut.st_moore !== exp_m || dut.st_mealy !== exp_y || LEDG[0] !== (exp_m == 3'd4))
        errors = errors + 1;
    end
  endtask

  initial begin
    KEY = 4'b0111; SW = 18'd0;
    repeat (4) @(posedge CLOCK_50); KEY[3] = 1'b1;
    repeat (4) @(posedge CLOCK_50);

    step_bit(1'b1, 3'd1, 2'd1, 1'b0);
    step_bit(1'b0, 3'd2, 2'd2, 1'b0);
    step_bit(1'b1, 3'd3, 2'd3, 1'b0);
    step_bit(1'b1, 3'd4, 2'd1, 1'b1);
    step_bit(1'b0, 3'd2, 2'd2, 1'b0);
    step_bit(1'b1, 3'd3, 2'd3, 1'b0);
    step_bit(1'b1, 3'd4, 2'd1, 1'b1);
    step_bit(1'b1, 3'd1, 2'd1, 1'b0);
    step_bit(1'b0, 3'd2, 2'd2, 1'b0);
    step_bit(1'b1, 3'd3, 2'd3, 1'b0);
    step_bit(1'b1, 3'd4, 2'd1, 1'b1);

    if (dut.hits !== 8'd3 || LEDR[7:0] !== 8'b10111011) errors = errors + 1;
    $display("tb_lab3_ex2_vhd: Mixed Verilog + VHDL Moore 1011 verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    #20 $finish;
  end
endmodule
