`timescale 1ns/1ps
module tb_lab3_ex4;
  reg CLOCK_50 = 1'b0;
  always #10 CLOCK_50 = ~CLOCK_50;
  reg [3:0] KEY;
  reg [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0] LEDG;
  wire [6:0] HEX0,HEX1,HEX2,HEX3,HEX4,HEX5,HEX6,HEX7;
  lab3_ex4 #(.CLK_HZ(80), .STUDENT_ID(32'h12345678)) dut(.CLOCK_50(CLOCK_50),.KEY(KEY),.SW(SW),.LEDR(LEDR),.LEDG(LEDG),
    .HEX0(HEX0),.HEX1(HEX1),.HEX2(HEX2),.HEX3(HEX3),.HEX4(HEX4),.HEX5(HEX5),.HEX6(HEX6),.HEX7(HEX7));
  integer timeout;
  reg [4:0] saved_addr;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0,tb_lab3_ex4);
    KEY=4'b0111; SW=18'd0; SW[1:0]=2'b11; // fastest speed for simulation
    repeat(4) @(posedge CLOCK_50); KEY[3]=1'b1;
    timeout=0;
    while(dut.a !== 5'd5 && timeout<150) begin @(posedge CLOCK_50); timeout=timeout+1; end
    if(dut.a !== 5'd5) begin $display("FAIL: scroller did not advance five characters"); $finish; end
    // After five steps, HEX4..HEX0 must contain H E L L O (active-low codes).
    if(HEX4!==7'b0001001 || HEX3!==7'b0000110 || HEX2!==7'b1000111 || HEX1!==7'b1000111 || HEX0!==7'b1000000) begin
      $display("FAIL: HELLO window wrong HEX4..0=%b %b %b %b %b",HEX4,HEX3,HEX2,HEX1,HEX0); $finish;
    end
    saved_addr=dut.a; SW[2]=1'b1;
    repeat(40) @(posedge CLOCK_50);
    if(dut.a !== saved_addr) begin $display("FAIL: pause did not stop scroller"); $finish; end
    SW[2]=1'b0;
    timeout=0;
    while(dut.a === saved_addr && timeout<40) begin @(posedge CLOCK_50); timeout=timeout+1; end
    if(dut.a === saved_addr) begin $display("FAIL: scroller did not resume"); $finish; end
    $display("PASS tb_lab3_ex4: synchronous ROM produces HELLO; pause/resume works");
    #40 $finish;
  end
endmodule
