`timescale 1ns/1ps
// controller (Bonus 1 & 3): extended with bne, zeroext (ori/andi), slti, jal, and jr
module controller (input  [5:0] op, funct,
                   input        zero,
                   output       memtoreg, memwrite,
                   output       pcsrc, alusrc,
                   output       regdst, regwrite,
                   output       jump, jal, jr, zeroext,
                   output [2:0] alucontrol,
                   output       branch);
  wire [2:0] aluop;
  wire       bne, regwrite_md;
  maindec md (.op(op), .memtoreg(memtoreg), .memwrite(memwrite), .branch(branch), .bne(bne),
              .alusrc(alusrc), .regdst(regdst), .regwrite(regwrite_md), .jump(jump),
              .jal(jal), .zeroext(zeroext), .aluop(aluop));
  aludec  ad (.funct(funct), .aluop(aluop), .alucontrol(alucontrol), .jr(jr));
  assign regwrite = regwrite_md & ~jr;             // jr does not write a register
  assign pcsrc    = (branch & zero) | (bne & ~zero);
endmodule
