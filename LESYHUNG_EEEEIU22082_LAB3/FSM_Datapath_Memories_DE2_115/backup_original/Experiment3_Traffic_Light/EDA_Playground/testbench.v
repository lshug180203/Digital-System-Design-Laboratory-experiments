`timescale 1ns/1ps
module tb_lab3_ex3;
  reg CLOCK_50 = 1'b0;
  always #10 CLOCK_50 = ~CLOCK_50;
  reg [3:0] KEY;
  reg [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0] LEDG;
  wire [6:0] HEX0,HEX1,HEX2,HEX3,HEX4,HEX5,HEX6,HEX7;
  lab3_ex3 #(.CLK_HZ(100)) dut(.CLOCK_50(CLOCK_50),.KEY(KEY),.SW(SW),.LEDR(LEDR),.LEDG(LEDG),
    .HEX0(HEX0),.HEX1(HEX1),.HEX2(HEX2),.HEX3(HEX3),.HEX4(HEX4),.HEX5(HEX5),.HEX6(HEX6),.HEX7(HEX7));
  task wait_state;
    input [2:0] target;
    integer timeout;
    begin
      timeout=0;
      while(dut.st !== target && timeout < 3000) begin @(posedge CLOCK_50); timeout=timeout+1; end
      if(dut.st !== target) begin $display("FAIL: timeout waiting state %0d, current %0d",target,dut.st); $finish; end
    end
  endtask
  task check_lights;
    input [2:0] target;
    begin
      case(target)
        3'd0: if(dut.ns!==3'b001 || dut.ew!==3'b100) begin $display("FAIL lights NS_G"); $finish; end
        3'd1: if(dut.ns!==3'b010 || dut.ew!==3'b100) begin $display("FAIL lights NS_Y"); $finish; end
        3'd2: if(dut.ns!==3'b100 || dut.ew!==3'b100) begin $display("FAIL lights ALL_RED_1"); $finish; end
        3'd3: if(dut.ns!==3'b100 || dut.ew!==3'b001) begin $display("FAIL lights EW_G"); $finish; end
        3'd4: if(dut.ns!==3'b100 || dut.ew!==3'b010) begin $display("FAIL lights EW_Y"); $finish; end
        3'd5: if(dut.ns!==3'b100 || dut.ew!==3'b100) begin $display("FAIL lights ALL_RED_2"); $finish; end
      endcase
      if(dut.ns[0] && dut.ew[0]) begin $display("FAIL: both roads green"); $finish; end
    end
  endtask
  task press_ped;
    begin
      @(negedge CLOCK_50); KEY[1]=1'b0;
      repeat(5) @(negedge CLOCK_50);
      KEY[1]=1'b1;
      repeat(5) @(negedge CLOCK_50);
    end
  endtask
  integer timeout;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0,tb_lab3_ex3);
    KEY=4'b0111; SW=18'd0; SW[17]=1'b1; // accelerated tick
    repeat(4) @(posedge CLOCK_50); KEY[3]=1'b1;
    repeat(3) @(posedge CLOCK_50);
    check_lights(3'd0);
    wait_state(3'd1); check_lights(3'd1); if(dut.t!==4'd2) begin $display("FAIL NS yellow duration"); $finish; end
    wait_state(3'd2); check_lights(3'd2);
    wait_state(3'd3); check_lights(3'd3); if(dut.t!==4'd8) begin $display("FAIL EW green duration"); $finish; end
    wait_state(3'd4); check_lights(3'd4);
    wait_state(3'd5); check_lights(3'd5);
    wait_state(3'd0); check_lights(3'd0);
    // Reset and verify a pedestrian request shortens a green phase to 2 seconds.
    KEY[3]=1'b0; repeat(3) @(posedge CLOCK_50); KEY[3]=1'b1;
    timeout=0;
    while(!(dut.st==3'd0 && dut.t==4'd7) && timeout<300) begin @(posedge CLOCK_50); timeout=timeout+1; end
    if(!(dut.st==3'd0 && dut.t==4'd7)) begin $display("FAIL: did not reach 7 seconds in NS green"); $finish; end
    press_ped();
    timeout=0;
    while(!(dut.st==3'd0 && dut.t==4'd2 && dut.req) && timeout<100) begin @(posedge CLOCK_50); timeout=timeout+1; end
    if(!(dut.st==3'd0 && dut.t==4'd2 && dut.req)) begin $display("FAIL: pedestrian request did not shorten green to 2 seconds"); $finish; end
    wait_state(3'd1);
    if(dut.req !== 1'b0) begin $display("FAIL: request flag not cleared at green end"); $finish; end
    $display("PASS tb_lab3_ex3: six phases, lamp safety, pedestrian shortening");
    #40 $finish;
  end
endmodule
