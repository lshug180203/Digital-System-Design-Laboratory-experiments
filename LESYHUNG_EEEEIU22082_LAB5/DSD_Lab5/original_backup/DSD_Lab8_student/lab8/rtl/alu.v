`timescale 1ns/1ps
// alu: 32-bit ALU of the single-cycle MIPS
//   alucontrol | operation        | used by
//      000     | a AND b          | and
//      001     | a OR  b          | or (and ori in Experiment 6)
//      010     | a + b            | add, addi, lw, sw
//      110     | a - b            | sub, beq (bne)
//      111     | slt (a < b)?1:0  | slt   (signed compare)
//   zero = 1 when result == 0 (beq tests a - b == 0)
module alu (input      [31:0] a, b,
            input      [2:0]  alucontrol,
            output reg [31:0] result,
            output            zero);
  // TODO: invert b for sub/slt (alucontrol[2]), add with carry-in alucontrol[2],
  // TODO: compute overflow, select and/or/sum/slt with a case on alucontrol[1:0],
  // TODO: and set zero when result == 0 (see the header comment and Lecture 9)
endmodule
