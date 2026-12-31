`timescale 1ns/1ps
// d_latch: Level-sensitive gated D latch (intentional inferred latch for Lab 2 Exp 3)
//   Transparent when g = 1 (q follows d), holds previous state when g = 0
/* verilator lint_off LATCH */
module d_latch (input      g,
                input      d,
                output reg q);
  always @(*) begin
    if (g) q = d;
  end
endmodule
/* verilator lint_on LATCH */
