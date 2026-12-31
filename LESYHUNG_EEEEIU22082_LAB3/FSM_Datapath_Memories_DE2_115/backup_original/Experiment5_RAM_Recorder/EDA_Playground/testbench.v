`timescale 1ns/1ps
module tb_lab3_ex5;
  reg CLOCK_50 = 1'b0;
  always #10 CLOCK_50 = ~CLOCK_50;
  reg [3:0] KEY;
  reg [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0] LEDG;
  wire [6:0] HEX0,HEX1,HEX2,HEX3,HEX4,HEX5,HEX6,HEX7;
  lab3_ex5 #(.CLK_HZ(40)) dut(.CLOCK_50(CLOCK_50),.KEY(KEY),.SW(SW),.LEDR(LEDR),.LEDG(LEDG),
    .HEX0(HEX0),.HEX1(HEX1),.HEX2(HEX2),.HEX3(HEX3),.HEX4(HEX4),.HEX5(HEX5),.HEX6(HEX6),.HEX7(HEX7));
  task key1_store;
    begin
      @(negedge CLOCK_50); KEY[1]=1'b0;
      repeat(5) @(negedge CLOCK_50);
      KEY[1]=1'b1;
      repeat(5) @(negedge CLOCK_50);
      repeat(4) @(negedge CLOCK_50);
    end
  endtask
  task key0_clear;
    begin
      @(negedge CLOCK_50); KEY[0]=1'b0;
      repeat(5) @(negedge CLOCK_50);
      KEY[0]=1'b1;
      repeat(5) @(negedge CLOCK_50);
      repeat(3) @(negedge CLOCK_50);
    end
  endtask
  task record_value;
    input [7:0] value;
    begin
      SW[7:0]=value;
      repeat(2) @(negedge CLOCK_50);
      key1_store();
    end
  endtask
  task wait_q;
    input [7:0] value;
    integer timeout;
    begin
      timeout=0;
      while(dut.q !== value && timeout<80) begin @(posedge CLOCK_50); timeout=timeout+1; end
      if(dut.q !== value) begin $display("FAIL: RAM output expected %02h got %02h",value,dut.q); $finish; end
    end
  endtask
  integer i;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0,tb_lab3_ex5);
    KEY=4'b0111; SW=18'd0;
    repeat(4) @(posedge CLOCK_50); KEY[3]=1'b1;
    record_value(8'h3C); record_value(8'hA5); record_value(8'h81);
    if(dut.len !== 5'd3) begin $display("FAIL: expected len=3 after recording"); $finish; end
    SW[17]=1'b1; repeat(4) @(posedge CLOCK_50);
    if(dut.st !== 2'd2) begin $display("FAIL: PLAY state not entered"); $finish; end
    wait_q(8'h3C);
    // Wait for the first and second playback address changes; reads are synchronous.
    i=0; while(!(dut.addr==4'd1 && dut.q==8'hA5) && i<100) begin @(posedge CLOCK_50); i=i+1; end
    if(!(dut.addr==4'd1 && dut.q==8'hA5)) begin $display("FAIL: second RAM word not played"); $finish; end
    i=0; while(!(dut.addr==4'd2 && dut.q==8'h81) && i<100) begin @(posedge CLOCK_50); i=i+1; end
    if(!(dut.addr==4'd2 && dut.q==8'h81)) begin $display("FAIL: third RAM word not played"); $finish; end
    i=0; while(!(dut.addr==4'd0 && dut.q==8'h3C) && i<100) begin @(posedge CLOCK_50); i=i+1; end
    if(!(dut.addr==4'd0 && dut.q==8'h3C)) begin $display("FAIL: playback did not wrap"); $finish; end
    // Return to record mode and append one more word.
    SW[17]=1'b0; repeat(4) @(posedge CLOCK_50);
    record_value(8'h0F);
    if(dut.len !== 5'd4) begin $display("FAIL: append after playback failed"); $finish; end
    // Fill the remaining locations and verify full protection.
    for(i=4;i<16;i=i+1) record_value(i[7:0]);
    if(dut.len !== 5'd16 || LEDG[2] !== 1'b1) begin $display("FAIL: full flag/length not asserted"); $finish; end
    record_value(8'hEE);
    if(dut.len !== 5'd16) begin $display("FAIL: recorder accepted data when full"); $finish; end
    key0_clear();
    if(dut.len !== 5'd0 || dut.st !== 2'd0) begin $display("FAIL: clear did not empty recorder"); $finish; end
    SW[17]=1'b1; repeat(5) @(posedge CLOCK_50);
    if(dut.st !== 2'd0 || LEDG[0] !== 1'b1) begin $display("FAIL: PLAY entered with empty memory"); $finish; end
    $display("PASS tb_lab3_ex5: write/read-first RAM, playback loop, append, full and clear");
    #40 $finish;
  end
endmodule
