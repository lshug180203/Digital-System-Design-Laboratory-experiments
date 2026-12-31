`timescale 1ns/1ps
// tb_lab2_bonus: Verification of Bonus MM:SS Countdown Timer with Alarm + 8-bit PWM Dimmer
module tb_lab2_bonus;
  reg         clk = 1'b0;
  reg  [3:0]  KEY;
  reg  [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer     k, pwm_high_cnt = 0, errors = 0;

  always #5 clk = ~clk;

  lab2_bonus_countdown #(.CLK_HZ(1000)) dut (
    .CLOCK_50(clk), .KEY(KEY), .SW(SW), .LEDR(LEDR), .LEDG(LEDG),
    .HEX0(HEX0), .HEX1(HEX1), .HEX2(HEX2), .HEX3(HEX3),
    .HEX4(HEX4), .HEX5(HEX5), .HEX6(HEX6), .HEX7(HEX7)
  );

  function [3:0] digit(input [6:0] seg);
    begin
      case (seg)
        7'b1000000: digit = 4'h0; 7'b1111001: digit = 4'h1;
        7'b0100100: digit = 4'h2; 7'b0110000: digit = 4'h3;
        7'b0011001: digit = 4'h4; 7'b0010010: digit = 4'h5;
        7'b0000010: digit = 4'h6; 7'b1111000: digit = 4'h7;
        7'b0000000: digit = 4'h8; 7'b0010000: digit = 4'h9;
        default:    digit = 4'hX;
      endcase
    end
  endfunction

  initial begin
    $dumpfile("lab2_bonus.vcd");
    $dumpvars(0, tb_lab2_bonus);
    KEY = 4'hF; SW = 18'd0;
    KEY[3] = 1'b0; #12; KEY[3] = 1'b1; #2;

    // 1. Test PWM Dimmer mode (SW[16]=1, duty = SW[8:1] = 8'd64 -> exactly 64/256 = 25% duty cycle!)
    SW[16] = 1'b1; SW[8:1] = 8'd64;
    pwm_high_cnt = 0;
    for (k = 0; k < 256; k = k + 1) begin
      @(posedge clk); #1;
      if (LEDR[0]) pwm_high_cnt = pwm_high_cnt + 1;
    end
    if (pwm_high_cnt !== 64) begin
      $display("ERROR PWM duty: got %0d/256 high clocks (expected 64)", pwm_high_cnt);
      errors = errors + 1;
    end
    SW[16] = 1'b0;

    // 2. Load 01:02 via SW[15:0] and KEY[1], then count down in x100 fast mode (10 clocks/tick)
    KEY[3] = 1'b0; #10; KEY[3] = 1'b1;
    SW[15:0] = 16'h0102; SW[17] = 1'b1;
    KEY[1] = 1'b0; @(posedge clk); #1; KEY[1] = 1'b1;
    if ({digit(HEX3), digit(HEX2), digit(HEX1), digit(HEX0)} !== 16'h0102 || LEDG[8] !== 1'b0) begin
      $display("ERROR load 01:02 failed");
      errors = errors + 1;
    end

    // Start countdown (SW[0] = 1): after 3 fast ticks (30 clocks) -> 00:59 (proves minute borrow!)
    SW[0] = 1'b1;
    for (k = 0; k < 31; k = k + 1) @(posedge clk);
    #1;
    if ({digit(HEX3), digit(HEX2), digit(HEX1), digit(HEX0)} !== 16'h0059) begin
      $display("ERROR minute borrow 01:02 -> 00:59 got %h%h:%h%h",
               digit(HEX3), digit(HEX2), digit(HEX1), digit(HEX0));
      errors = errors + 1;
    end

    // Remaining 59 ticks (590 clocks) -> reaches 00:00, stops at 00:00, triggers alarm LEDG[8]=1 & LEDR=3FFFF!
    for (k = 0; k < 600; k = k + 1) @(posedge clk);
    #1;
    if ({digit(HEX3), digit(HEX2), digit(HEX1), digit(HEX0)} !== 16'h0000 ||
        LEDG[8] !== 1'b1 || LEDR !== 18'h3FFFF) begin
      $display("ERROR alarm at 00:00: time=%h%h:%h%h alarm=%b LEDR=%h",
               digit(HEX3), digit(HEX2), digit(HEX1), digit(HEX0), LEDG[8], LEDR);
      errors = errors + 1;
    end

    // Wait 250 clocks (tick_flash toggles at 1000/4 = 250 clocks) -> LEDR flashes OFF (18'h00000)
    for (k = 0; k < 250; k = k + 1) @(posedge clk);
    #1;
    if (LEDR !== 18'h00000 || LEDG[8] !== 1'b1) begin
      $display("ERROR alarm flash toggle failed: LEDR=%h", LEDR);
      errors = errors + 1;
    end

    // Clear silences alarm
    KEY[0] = 1'b0; @(posedge clk); #1; KEY[0] = 1'b1;
    if (LEDG[8] !== 1'b0) errors = errors + 1;

    $display("tb_lab2_bonus: Countdown timer borrow, alarm flash, and PWM dimmer verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
