`timescale 1ns/1ps
// aludec: ALU decoder - ALUOp from the main decoder + funct -> alucontrol
//   aluop = 00 : add (lw, sw, addi)      aluop = 01 : subtract (beq)
//   aluop = 1x : look at funct (R-type)
module aludec (input      [5:0] funct,
               input      [1:0] aluop,
               output reg [2:0] alucontrol);
  always @(*)
    case (aluop)
      2'b00: alucontrol = 3'b010;            // add
      2'b01: alucontrol = 3'b110;            // sub
      default: case (funct)                  // R-type
        6'b100000: alucontrol = 3'b010;      // add
        // TODO: add the funct rows for sub, and, or, slt (Table 9)
        default:   alucontrol = 3'bxxx;      // unknown funct
      endcase
    endcase
endmodule
