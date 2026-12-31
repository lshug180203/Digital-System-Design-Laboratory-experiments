`timescale 1ns/1ps
module tb_lab3_ex2;
  reg CLOCK_50 = 1'b0;
  always #10 CLOCK_50 = ~CLOCK_50;
  reg [3:0] KEY;
  reg [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0] LEDG;
  wire [6:0] HEX0,HEX1,HEX2,HEX3,HEX4,HEX5,HEX6,HEX7;
  lab3_ex2 dut(.CLOCK_50(CLOCK_50),.KEY(KEY),.SW(SW),.LEDR(LEDR),.LEDG(LEDG),
    .HEX0(HEX0),.HEX1(HEX1),.HEX2(HEX2),.HEX3(HEX3),.HEX4(HEX4),.HEX5(HEX5),.HEX6(HEX6),.HEX7(HEX7));
  task enter_bit;
    begin
      @(negedge CLOCK_50); KEY[1]=1'b0;
      repeat(5) @(negedge CLOCK_50);
      KEY[1]=1'b1;
      repeat(5) @(negedge CLOCK_50);
    end
  endtask
  task step_bit;
    input xval; input [2:0] exp_m; input [1:0] exp_y; input exp_mealy_z;
    begin
      SW[0]=xval; #1;
      if(dut.z_mealy !== exp_mealy_z) begin $display("FAIL: Mealy pre-edge output x=%b",xval); $finish; end
      enter_bit();
      if(dut.st_moore !== exp_m || dut.st_mealy !== exp_y) begin
        $display("FAIL: state mismatch x=%b Moore=%0d Mealy=%0d expected=%0d/%0d",xval,dut.st_moore,dut.st_mealy,exp_m,exp_y); $finish;
      end
    end
  endtask
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0,tb_lab3_ex2);
    KEY=4'b0111; SW=18'd0;
    repeat(4) @(posedge CLOCK_50); KEY[3]=1'b1;
    repeat(4) @(posedge CLOCK_50);
    step_bit(1'b1,3'd1,2'd1,1'b0);
    step_bit(1'b0,3'd2,2'd2,1'b0);
    step_bit(1'b1,3'd3,2'd3,1'b0);
    step_bit(1'b1,3'd4,2'd1,1'b1);
    step_bit(1'b0,3'd2,2'd2,1'b0);
    step_bit(1'b1,3'd3,2'd3,1'b0);
    step_bit(1'b1,3'd4,2'd1,1'b1);
    step_bit(1'b1,3'd1,2'd1,1'b0);
    step_bit(1'b0,3'd2,2'd2,1'b0);
    step_bit(1'b1,3'd3,2'd3,1'b0);
    step_bit(1'b1,3'd4,2'd1,1'b1);
    if(dut.hits !== 8'd3) begin $display("FAIL: expected 3 detections, got %0d",dut.hits); $finish; end
    if(dut.history !== 8'b10111011) begin $display("FAIL: history expected 10111011, got %b",dut.history); $finish; end
    $display("PASS tb_lab3_ex2: overlapping 1011, Moore/Mealy timing, 3 hits and history");
    #40 $finish;
  end
endmodule
