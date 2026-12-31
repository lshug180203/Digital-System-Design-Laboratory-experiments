`timescale 1ns/1ps
// tb_lab3_bonus: Verification of Switch Debouncer + 4-Digit Programmable Combination Lock
module tb_lab3_bonus;
  reg         CLOCK_50 = 1'b0;
  reg  [3:0]  KEY;
  reg  [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer     errors = 0;

  always #10 CLOCK_50 = ~CLOCK_50;

  // STABLE_CLKS = 8 clocks for fast simulation of bounce rejection vs stable edge acceptance
  lab3_bonus_lock #(.STABLE_CLKS(8), .INIT_CODE(16'h2082)) dut (
    .CLOCK_50(CLOCK_50), .KEY(KEY), .SW(SW), .LEDR(LEDR), .LEDG(LEDG),
    .HEX0(HEX0), .HEX1(HEX1), .HEX2(HEX2), .HEX3(HEX3),
    .HEX4(HEX4), .HEX5(HEX5), .HEX6(HEX6), .HEX7(HEX7)
  );

  task enter_key1(input [3:0] d);
    begin
      SW[3:0] = d;
      @(negedge CLOCK_50); KEY[1] = 1'b0;
      repeat (4) @(negedge CLOCK_50);
      KEY[1] = 1'b1;
      repeat (5) @(negedge CLOCK_50);
    end
  endtask

  task enter_sw16_bounced(input [3:0] d);
    begin
      SW[3:0] = d;
      // Chatter < 8 clocks must be completely rejected by sw_debounce!
      @(negedge CLOCK_50); SW[16] = 1'b1;
      repeat (3) @(negedge CLOCK_50); SW[16] = 1'b0;
      repeat (2) @(negedge CLOCK_50); SW[16] = 1'b1;
      repeat (4) @(negedge CLOCK_50); SW[16] = 1'b0;
      repeat (4) @(negedge CLOCK_50);
      // Now hold stable >= 8 clocks -> produces strictly ONE sw_enter pulse!
      SW[16] = 1'b1;
      repeat (12) @(negedge CLOCK_50);
      SW[16] = 1'b0;
      repeat (12) @(negedge CLOCK_50);
    end
  endtask

  task press_clear;
    begin
      @(negedge CLOCK_50); KEY[0] = 1'b0;
      repeat (4) @(negedge CLOCK_50);
      KEY[0] = 1'b1;
      repeat (5) @(negedge CLOCK_50);
    end
  endtask

  initial begin
    $dumpfile("lab3_bonus.vcd");
    $dumpvars(0, tb_lab3_bonus);
    KEY = 4'b0111; SW = 18'd0;
    repeat (4) @(posedge CLOCK_50); KEY[3] = 1'b1;
    repeat (4) @(posedge CLOCK_50);

    // 1. Unlock default code 2-0-8-2 using bouncy SW[16] for first two digits and KEY[1] for last two!
    enter_sw16_bounced(4'h2);
    if (dut.idx !== 2'd1) begin
      $display("ERROR switch debouncer failed bounce test: idx=%0d", dut.idx);
      errors = errors + 1;
    end
    enter_sw16_bounced(4'h0);
    enter_key1(4'h8);
    enter_key1(4'h2);
    if (LEDG[8] !== 1'b1 || LEDR[17] !== 1'b0) begin
      $display("ERROR unlock 2082 failed: LEDG[8]=%b", LEDG[8]);
      errors = errors + 1;
    end

    // 2. Reprogram code to 5-A-3-C while unlocked (SW[17]=1) -> auto-locks after 4th digit!
    SW[17] = 1'b1; repeat (3) @(posedge CLOCK_50);
    enter_key1(4'h5);
    enter_key1(4'hA);
    enter_key1(4'h3);
    enter_key1(4'hC);
    SW[17] = 1'b0; repeat (3) @(posedge CLOCK_50);
    if (LEDG[8] !== 1'b0) errors = errors + 1; // now locked with new code

    // 3. Old code 2-0-8-2 must now FAIL (strike 1), while new code 5-A-3-C unlocks!
    enter_key1(4'h2); enter_key1(4'h0); enter_key1(4'h8); enter_key1(4'h2);
    if (LEDG[8] !== 1'b0 || dut.tries !== 2'd1) errors = errors + 1;
    enter_key1(4'h5); enter_key1(4'hA); enter_key1(4'h3); enter_key1(4'hC);
    if (LEDG[8] !== 1'b1 || dut.tries !== 2'd0) errors = errors + 1;

    // 4. Lock via KEY[0], then enter 3 wrong codes -> triggers ST_ALARM (LEDR[17] = 1)
    press_clear();
    if (LEDG[8] !== 1'b0) errors = errors + 1;
    enter_key1(4'h0); enter_key1(4'h0); enter_key1(4'h0); enter_key1(4'h0);
    enter_key1(4'h1); enter_key1(4'h1); enter_key1(4'h1); enter_key1(4'h1);
    enter_key1(4'h9); enter_key1(4'h9); enter_key1(4'h9); enter_key1(4'h9);
    if (LEDR[17] !== 1'b1 || LEDG[8] !== 1'b0) begin
      $display("ERROR 3-strike alarm did not assert: LEDR[17]=%b", LEDR[17]);
      errors = errors + 1;
    end
    // KEY[0] clear must NOT bypass ST_ALARM!
    press_clear();
    if (LEDR[17] !== 1'b1) errors = errors + 1;

    $display("tb_lab3_bonus: switch debouncer, 2082 unlock, reprogramming, and 3-strike alarm verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    #20 $finish;
  end
endmodule
