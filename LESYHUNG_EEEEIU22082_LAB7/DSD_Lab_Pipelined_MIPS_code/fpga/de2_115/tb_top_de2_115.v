// tb_top_de2_115: Self-checking testbench for the Terasic DE2-115 top-level wrapper
//   Tests active-low KEY[0] (reset), KEY[1] (step), SW[17] (run), SW[7:5] (sel),
//   SW[4:0] (addr), full 32-bit HEX7..HEX0 seven-segment decode, LEDR/LEDG mapping,
//   and automatic run mode (SW[17] = 1).
`timescale 1ns/1ps
module tb_top_de2_115;
  reg         CLOCK_50 = 0;
  reg  [3:0]  KEY = 4'b1110;      // active-low: KEY[0]=0 asserts reset
  reg  [17:0] SW  = 18'd0;        // SW[17]=0 single-step, sel=000, addr=00000
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;

  integer n, i, errors, auto_cycles;
  reg [31:0] pc_val, ins_val, hex_decoded, reg_val, mem_val, cyc_val;
  reg [31:0] exp_regs [2:7];

  // Fast parameters for simulation: DIV=4 (divide by 32), DB=2 (4-cycle debounce)
  top_de2_115 #(.DIV(4), .DB(2), .MEMFILE("fpga/de2_115/mipstest.hex")) dut (
    .CLOCK_50 (CLOCK_50),
    .KEY      (KEY),
    .SW       (SW),
    .LEDR     (LEDR),
    .LEDG     (LEDG),
    .HEX0     (HEX0), .HEX1 (HEX1), .HEX2 (HEX2), .HEX3 (HEX3),
    .HEX4     (HEX4), .HEX5 (HEX5), .HEX6 (HEX6), .HEX7 (HEX7)
  );

  always #10 CLOCK_50 = ~CLOCK_50;   // 50 MHz (20 ns period)

  function [3:0] seg2hex(input [6:0] s);
    begin
      case (s)
        7'b1000000: seg2hex = 4'h0;  7'b1111001: seg2hex = 4'h1;
        7'b0100100: seg2hex = 4'h2;  7'b0110000: seg2hex = 4'h3;
        7'b0011001: seg2hex = 4'h4;  7'b0010010: seg2hex = 4'h5;
        7'b0000010: seg2hex = 4'h6;  7'b1111000: seg2hex = 4'h7;
        7'b0000000: seg2hex = 4'h8;  7'b0010000: seg2hex = 4'h9;
        7'b0001000: seg2hex = 4'hA;  7'b0000011: seg2hex = 4'hB;
        7'b1000110: seg2hex = 4'hC;  7'b0100001: seg2hex = 4'hD;
        7'b0000110: seg2hex = 4'hE;  7'b0001110: seg2hex = 4'hF;
        default:    seg2hex = 4'hx;
      endcase
    end
  endfunction

  task read_hex(output [31:0] v);
    begin
      v = {seg2hex(HEX7), seg2hex(HEX6), seg2hex(HEX5), seg2hex(HEX4),
           seg2hex(HEX3), seg2hex(HEX2), seg2hex(HEX1), seg2hex(HEX0)};
    end
  endtask

  task press_step;
    begin
      KEY[1] = 1'b0; repeat (12) @(posedge CLOCK_50);
      KEY[1] = 1'b1; repeat (12) @(posedge CLOCK_50);
    end
  endtask

  task do_reset;
    begin
      KEY[0] = 1'b0; repeat (12) @(posedge CLOCK_50);
      KEY[0] = 1'b1; repeat (12) @(posedge CLOCK_50);
    end
  endtask

  initial begin
    $dumpfile("sim/tb_top_de2_115.vcd");
    $dumpvars(0, tb_top_de2_115);

    errors = 0;
    exp_regs[2] = 32'h00000007;
    exp_regs[3] = 32'h0000000c;
    exp_regs[4] = 32'h00000001;
    exp_regs[5] = 32'h0000000b;
    exp_regs[6] = 32'h00000000;
    exp_regs[7] = 32'h00000007;

    // ---------------------------------------------------------
    // Test 1: Single-step mode (SW[17] = 0), 26 presses
    // ---------------------------------------------------------
    SW[17] = 1'b0;
    do_reset;
    $display("=== Test 1: DE2-115 Single-Step Mode (26 presses) ===");
    $display("step | PCF(HEX) InstrD(HEX) | StallD FlushE FlushD FwdAE FwdBE FwdD | MW done");
    for (n = 1; n <= 26; n = n + 1) begin
      SW[7:5] = 3'd0; #2; read_hex(pc_val);
      if (LEDR[15:13] !== 3'd0) begin
        $display("ERROR: LEDR[15:13] sel echo mismatch at step %0d", n - 1);
        errors = errors + 1;
      end
      SW[7:5] = 3'd1; #2; read_hex(ins_val);
      $display("%4d | %08h %08h    |   %b      %b      %b     %b    %b    %b   |  %b   %b",
               n - 1, pc_val, ins_val,
               LEDR[0], LEDR[1], LEDR[2], LEDR[4:3], LEDR[6:5], LEDR[7],
               LEDR[8], LEDG[8]);
      if ((n - 1) == 0 && (pc_val !== 32'h00000000 || ins_val !== 32'h00000000)) begin
        $display("ERROR: initial reset state mismatch"); errors = errors + 1;
      end
      if ((n - 1) == 7 && (LEDR[0] !== 1'b1 || LEDR[1] !== 1'b1)) begin
        $display("ERROR: expected StallD=1, FlushE=1 at step 7"); errors = errors + 1;
      end
      if ((n - 1) == 11 && LEDR[2] !== 1'b1) begin
        $display("ERROR: expected FlushD=1 (taken beq) at step 11"); errors = errors + 1;
      end
      press_step;
    end

    // Verify register file via HEX7..HEX0 (sel = 011)
    SW[7:5] = 3'd3;
    for (i = 2; i <= 7; i = i + 1) begin
      SW[4:0] = i[4:0]; #2; read_hex(reg_val);
      if (LEDG[4:0] !== i[4:0]) begin
        $display("ERROR: LEDG[4:0] addr echo mismatch for R[%0d]", i); errors = errors + 1;
      end
      $display("R[%0d] = %08h (expected %08h)", i, reg_val, exp_regs[i]);
      if (reg_val !== exp_regs[i]) begin
        $display("ERROR: R[%0d] mismatch", i); errors = errors + 1;
      end
    end

    // Verify Mem[84] (word addr = 21) via HEX7..HEX0 (sel = 100)
    SW[7:5] = 3'd4; SW[4:0] = 5'd21; #2; read_hex(mem_val);
    $display("Mem[84] = %08h (expected 00000007)", mem_val);
    if (mem_val !== 32'h00000007) begin
      $display("ERROR: Mem[84] mismatch"); errors = errors + 1;
    end

    // Verify cycle counter via HEX7..HEX0 (sel = 101)
    SW[7:5] = 3'd5; SW[4:0] = 5'd0; #2; read_hex(cyc_val);
    $display("cycles = %0d, done(LEDG[8]) = %b", cyc_val, LEDG[8]);
    if (cyc_val !== 32'd26 || LEDG[8] !== 1'b1) begin
      $display("ERROR: expected cycles=26 and done=1"); errors = errors + 1;
    end

    // ---------------------------------------------------------
    // Test 2: Automatic run mode (SW[17] = 1)
    // ---------------------------------------------------------
    $display("=== Test 2: DE2-115 Auto-Run Mode (SW[17] = 1) ===");
    SW[17] = 1'b1; SW[7:5] = 3'd4; SW[4:0] = 5'd21;
    do_reset;
    if (LEDR[17] !== 1'b1) begin
      $display("ERROR: LEDR[17] run indicator not asserted"); errors = errors + 1;
    end
    auto_cycles = 0;
    while (LEDG[8] !== 1'b1 && auto_cycles < 2000) begin
      @(posedge CLOCK_50);
      auto_cycles = auto_cycles + 1;
    end
    #2; read_hex(mem_val);
    $display("Auto-run completed in %0d board clk edges: done=%b Mem[84]=%08h",
             auto_cycles, LEDG[8], mem_val);
    if (LEDG[8] !== 1'b1 || mem_val !== 32'h00000007) begin
      $display("ERROR: auto-run mode failed to reach Mem[84]=7"); errors = errors + 1;
    end

    if (errors == 0) $display("PASS tb_top_de2_115");
    else             $display("FAIL tb_top_de2_115 : %0d errors", errors);
    $finish;
  end
endmodule
