`timescale 1ns/1ps
// tb_de2_115: Self-checking testbench for the Terasic DE2-115 top-level wrapper (top_de2_115)
// Verifies active-low KEY[0] reset, KEY[1] single-step, SW[10]=0 (Table 17.1 layout) and
// SW[10]=1 (full 32-bit HEX7..HEX0 layout), LEDR/LEDG hazard & done indicators, and Mem[100]=25.
module tb_de2_115;
  reg         CLOCK_50 = 0;
  reg  [3:0]  KEY = 4'b1111;          // active-low push buttons (1 = released)
  reg  [17:0] SW  = 18'b0;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer     k, errors = 0;

  top_de2_115 dut (CLOCK_50, KEY, SW, LEDR, LEDG, HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7);

  // Speed up debounce & divider counters for simulation (RTL defaults: DIV=23, DB=19)
  defparam dut.board.DIV = 3;
  defparam dut.board.DB  = 2;

  always #10 CLOCK_50 = ~CLOCK_50;    // 50 MHz (20 ns period)

  function [3:0] hex_decode(input [6:0] seg);
    case (seg)
      7'b1000000: hex_decode = 4'h0;  7'b1111001: hex_decode = 4'h1;
      7'b0100100: hex_decode = 4'h2;  7'b0110000: hex_decode = 4'h3;
      7'b0011001: hex_decode = 4'h4;  7'b0010010: hex_decode = 4'h5;
      7'b0000010: hex_decode = 4'h6;  7'b1111000: hex_decode = 4'h7;
      7'b0000000: hex_decode = 4'h8;  7'b0010000: hex_decode = 4'h9;
      7'b0001000: hex_decode = 4'hA;  7'b0000011: hex_decode = 4'hB;
      7'b1000110: hex_decode = 4'hC;  7'b0100001: hex_decode = 4'hD;
      7'b0000110: hex_decode = 4'hE;  7'b0001110: hex_decode = 4'hF;
      default:    hex_decode = 4'hx;
    endcase
  endfunction

  wire [31:0] hex32 = {
    hex_decode(HEX7), hex_decode(HEX6), hex_decode(HEX5), hex_decode(HEX4),
    hex_decode(HEX3), hex_decode(HEX2), hex_decode(HEX1), hex_decode(HEX0)
  };
  wire [15:0] hex16 = hex32[15:0];

  task press_key(input integer idx);
    begin
      KEY[idx] = 1'b0;                // active-low press
      repeat (12) @(posedge CLOCK_50);
      KEY[idx] = 1'b1;                // release
      repeat (12) @(posedge CLOCK_50);
    end
  endtask

  task check_val(input [2:0] sel, input [4:0] addr, input [31:0] exp, input [8*14-1:0] label);
    begin
      SW[7:5] = sel; SW[4:0] = addr;
      // Full 32-bit mode (SW[10]=1)
      SW[10] = 1'b1; SW[8] = 1'b0; #2;
      if (hex32 !== exp) begin
        $display("FAIL %s (32-bit HEX7..0): got %h expected %h", label, hex32, exp);
        errors = errors + 1;
      end
      // Table 17.1 16-bit half mode (SW[10]=0)
      SW[10] = 1'b0; SW[8] = 1'b0; #2;
      if (hex16 !== exp[15:0] || hex_decode(HEX5) !== {1'b0, sel}) begin
        $display("FAIL %s (lower16/HEX5): got %h / %h expected %h / %h",
                 label, hex16, hex_decode(HEX5), exp[15:0], {1'b0, sel});
        errors = errors + 1;
      end
      SW[8] = 1'b1; #2;
      if (hex16 !== exp[31:16]) begin
        $display("FAIL %s (upper16): got %h expected %h", label, hex16, exp[31:16]);
        errors = errors + 1;
      end
      $display("ok   %s = %h (verified on HEX7..0 and HEX3..0+SW8)", label, exp);
    end
  endtask

  initial begin
    press_key(0);                     // Reset via KEY[0]
    // Verify reset state: PCF = 0, done = 0
    check_val(3'b000, 5'd0, 32'h00000000, "reset PCF     ");
    if (LEDR[9] !== 1'b0 || LEDG[0] !== 1'b0) begin
      $display("FAIL done LED not 0 after reset"); errors = errors + 1;
    end

    // Step 26 cycles to execute riscvtest through store M[100] = 25
    for (k = 1; k <= 26; k = k + 1) begin
      press_key(1);
      if (k == 4) begin
        // Press 4 (cycle 5): ForwardAE = 10 -> LEDR[6:5] = 2'b10
        if (LEDR[6:5] !== 2'b10) begin
          $display("FAIL press 4 ForwardAE LEDR[6:5]=%b expected 10", LEDR[6:5]);
          errors = errors + 1;
        end
      end
      if (k == 10) begin
        // Press 10 (cycle 11): FlushD=1, FlushE=1 -> LEDR[2:1]=11
        if (LEDR[2:1] !== 2'b11) begin
          $display("FAIL press 10 Flush LEDR[2:1]=%b expected 11", LEDR[2:1]);
          errors = errors + 1;
        end
      end
      if (k == 17) begin
        // Press 17 (cycle 18): StallD=1, FlushE=1, MemWriteM=1
        if (LEDR[0] !== 1'b1 || LEDR[2] !== 1'b1 || LEDR[8] !== 1'b1) begin
          $display("FAIL press 17 stall/flush/memw LEDR=%b", LEDR[9:0]);
          errors = errors + 1;
        end
      end
    end

    // After 26 presses: done LED (LEDR[9] and LEDG[0]) must be 1
    if (LEDR[9] !== 1'b1 || LEDG[0] !== 1'b1) begin
      $display("FAIL done LED not asserted after 26 presses (LEDR[9]=%b LEDG[0]=%b)", LEDR[9], LEDG[0]);
      errors = errors + 1;
    end else begin
      $display("ok   done LED asserted on LEDR[9] and LEDG[0] after 26 presses");
    end

    check_val(3'b011, 5'd2,  32'h00000019, "reg x2        ");
    check_val(3'b011, 5'd9,  32'h00000012, "reg x9        ");
    check_val(3'b100, 5'd24, 32'h00000007, "Mem[96]       ");
    check_val(3'b100, 5'd25, 32'h00000019, "Mem[100]      ");
    check_val(3'b101, 5'd0,  32'h0000001A, "cycles (26)   ");

    // Test slow auto-run mode (SW[9] = 1)
    SW[9] = 1'b1;
    repeat (200) @(posedge CLOCK_50);
    SW[9] = 1'b0;
    SW[10] = 1'b1; SW[7:5] = 3'b000; #2;
    if (hex32 < 32'h50 || hex32 > 32'h58) begin
      $display("FAIL auto-run PCF=%h outside final loop 0x50..0x58", hex32);
      errors = errors + 1;
    end else begin
      $display("ok   auto-run mode PCF = %h (inside final loop 0x50..0x58)", hex32);
    end

    if (errors == 0) $display("PASS tb_de2_115");
    else             $display("FAIL tb_de2_115: %0d errors", errors);
    $finish;
  end
endmodule
