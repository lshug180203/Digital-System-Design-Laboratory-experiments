`timescale 1ns/1ps
module tb_lab3_ex1;
  reg CLOCK_50 = 1'b0;
  always #10 CLOCK_50 = ~CLOCK_50;
  reg [3:0] KEY;
  reg [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0] LEDG;
  wire [6:0] HEX0,HEX1,HEX2,HEX3,HEX4,HEX5,HEX6,HEX7;
  lab3_ex1 dut(.CLOCK_50(CLOCK_50),.KEY(KEY),.SW(SW),.LEDR(LEDR),.LEDG(LEDG),
    .HEX0(HEX0),.HEX1(HEX1),.HEX2(HEX2),.HEX3(HEX3),.HEX4(HEX4),.HEX5(HEX5),.HEX6(HEX6),.HEX7(HEX7));
  task press_key1;
    begin
      @(negedge CLOCK_50); KEY[1]=1'b0;
      repeat(6) @(negedge CLOCK_50);
      KEY[1]=1'b1;
      repeat(6) @(negedge CLOCK_50);
    end
  endtask
  task press_key0;
    begin
      @(negedge CLOCK_50); KEY[0]=1'b0;
      repeat(6) @(negedge CLOCK_50);
      KEY[0]=1'b1;
      repeat(6) @(negedge CLOCK_50);
    end
  endtask
  integer i;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0,tb_lab3_ex1);
    KEY=4'b0111; SW=18'd0; // KEY3 asserted low; other keys released
    repeat(4) @(posedge CLOCK_50);
    KEY[3]=1'b1;
    repeat(4) @(posedge CLOCK_50);
    for(i=0;i<5;i=i+1) press_key1();
    if(dut.presses !== 8'd5) begin $display("FAIL: expected 5 one-pulse counts, got %0d",dut.presses); $finish; end
    @(negedge CLOCK_50); KEY[1]=1'b0;
    repeat(40) @(negedge CLOCK_50); // long press: level counter must count many clocks
    if(dut.level_cnt < 32'd30) begin $display("FAIL: level counter did not count while held"); $finish; end
    KEY[1]=1'b1;
    repeat(6) @(negedge CLOCK_50);
    press_key0();
    if(dut.presses !== 8'd0 || dut.level_cnt !== 32'd0) begin
      $display("FAIL: KEY0 clear did not clear both counters"); $finish;
    end
    $display("PASS tb_lab3_ex1: one press = one pulse; level count differs; clear works");
    #40 $finish;
  end
endmodule
