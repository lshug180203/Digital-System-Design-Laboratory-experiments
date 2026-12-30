`timescale 1ns/1ps
// aludec (Bonus 1 & 3): supports 3-bit aluop for add/sub/R-type/ori/andi/slti and detects jr
module aludec (input      [5:0] funct,
               input      [2:0] aluop,
               output reg [2:0] alucontrol,
               output           jr);
  assign jr = (aluop == 3'b010) && (funct == 6'b001000);
  always @(*)
    case (aluop)
      3'b000: alucontrol = 3'b010;            // add  (lw, sw, addi, j, jal)
      3'b001: alucontrol = 3'b110;            // sub  (beq, bne)
      3'b011: alucontrol = 3'b001;            // or   (ori)
      3'b100: alucontrol = 3'b000;            // and  (andi)
      3'b101: alucontrol = 3'b111;            // slt  (slti)
      3'b010: case (funct)                    // R-type
        6'b100000: alucontrol = 3'b010;       // add
        6'b100010: alucontrol = 3'b110;       // sub
        6'b100100: alucontrol = 3'b000;       // and
        6'b100101: alucontrol = 3'b001;       // or
        6'b101010: alucontrol = 3'b111;       // slt
        6'b001000: alucontrol = 3'b010;       // jr (ALU output unused; avoid X propagation)
        default:   alucontrol = 3'bxxx;       // unknown funct
      endcase
      default: alucontrol = 3'bxxx;
    endcase
endmodule
