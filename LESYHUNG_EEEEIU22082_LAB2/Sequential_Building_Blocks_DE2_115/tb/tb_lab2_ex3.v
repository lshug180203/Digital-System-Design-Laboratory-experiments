`timescale 1ns/1ps
// tb_lab2_ex3: DE2-115 board-level testbench for Lab 2 Experiment 3 (Steps 1..9)
module tb_lab2_ex3;
  reg  [3:0]  KEY;
  reg  [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer     errors = 0;

  lab2_ex3 dut (
    .CLOCK_50(1'b0), .KEY(KEY), .SW(SW), .LEDR(LEDR), .LEDG(LEDG),
    .HEX0(HEX0), .HEX1(HEX1), .HEX2(HEX2), .HEX3(HEX3),
    .HEX4(HEX4), .HEX5(HEX5), .HEX6(HEX6), .HEX7(HEX7)
  );

  task press_key0;
    begin
      KEY[0] = 1'b0; #5;
      KEY[0] = 1'b1; #5;
    end
  endtask

  initial begin
    $dumpfile("lab2_ex3.vcd");
    $dumpvars(0, tb_lab2_ex3);
    KEY = 4'b1111; SW = 18'd0;

    // Step 1: Press KEY1 (async reset) + clock edge for sync reset
    KEY[1] = 1'b0; #4;
    if (LEDR[1] !== 1'b0 || LEDR[17:10] !== 8'h00) errors = errors + 1;
    press_key0();
    KEY[1] = 1'b1; #4;

    // Step 2: SW1=1 (latch transparent), toggle SW0 -> LEDR0 follows immediately; LEDR1,2 hold 0
    SW[1] = 1'b1; SW[0] = 1'b0; #4;
    SW[0] = 1'b1; #4;
    if (LEDR[0] !== 1'b1 || LEDR[1] !== 1'b0 || LEDR[2] !== 1'b0) errors = errors + 1;

    // Step 3: SW1=0 (latch hold), toggle SW0=0 -> LEDR0 holds 1
    SW[1] = 1'b0; SW[0] = 1'b0; #4;
    if (LEDR[0] !== 1'b1) errors = errors + 1;

    // Step 4 & 5: SW0=1, press KEY0 -> LEDR1=1, LEDR2=1; drop SW0=0 without KEY0 -> hold 1
    SW[0] = 1'b1; SW[2] = 1'b1; SW[17:10] = 8'hA5;
    press_key0();
    if (LEDR[1] !== 1'b1 || LEDR[2] !== 1'b1 || LEDR[17:10] !== 8'hA5) errors = errors + 1;
    SW[0] = 1'b0; SW[17:10] = 8'h5A; #5;
    if (LEDR[1] !== 1'b1 || LEDR[2] !== 1'b1 || LEDR[17:10] !== 8'hA5) errors = errors + 1;

    // Step 6 & 7: Hold KEY1=0 -> LEDR1 & reg clear immediately, LEDR2 waits for KEY0 press!
    KEY[1] = 1'b0; #5;
    if (LEDR[1] !== 1'b0 || LEDR[17:10] !== 8'h00 || LEDR[2] !== 1'b1) errors = errors + 1;
    press_key0();
    if (LEDR[2] !== 1'b0) errors = errors + 1;

    // Step 8 & 9: Register enable SW2=0 (hold) vs SW2=1 (load 0xA5)
    KEY[1] = 1'b1; SW[2] = 1'b0; SW[17:10] = 8'hA5;
    press_key0();
    if (LEDR[17:10] !== 8'h00) errors = errors + 1;
    SW[2] = 1'b1;
    press_key0();
    if (LEDR[17:10] !== 8'hA5 || HEX1 !== 7'b0001000 || HEX0 !== 7'b0010010) errors = errors + 1;

    $display("tb_lab2_ex3: Steps 1-9 verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
