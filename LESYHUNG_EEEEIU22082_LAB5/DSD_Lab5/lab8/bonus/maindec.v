`timescale 1ns/1ps
// maindec (Bonus 1 & 3): extended with bne, ori, andi, slti, jal (and R-type jr via aludec)
//   controls = {regwrite, regdst, alusrc, branch, bne, memwrite, memtoreg, jump, jal, zeroext, aluop[2:0]}
module maindec (input  [5:0] op,
                output       memtoreg, memwrite, branch, bne, alusrc,
                output       regdst, regwrite, jump, jal, zeroext,
                output [2:0] aluop);
  reg [12:0] controls;
  assign {regwrite, regdst, alusrc, branch, bne, memwrite,
          memtoreg, jump, jal, zeroext, aluop} = controls;
  always @(*)
    case (op)
      6'b000000: controls = 13'b1_1_0_0_0_0_0_0_0_0_010;  // R-type (jr masked in controller)
      6'b100011: controls = 13'b1_0_1_0_0_0_1_0_0_0_000;  // lw
      6'b101011: controls = 13'b0_0_1_0_0_1_0_0_0_0_000;  // sw
      6'b000100: controls = 13'b0_0_0_1_0_0_0_0_0_0_001;  // beq
      6'b000101: controls = 13'b0_0_0_0_1_0_0_0_0_0_001;  // bne  (Exp. 6)
      6'b001000: controls = 13'b1_0_1_0_0_0_0_0_0_0_000;  // addi
      6'b001010: controls = 13'b1_0_1_0_0_0_0_0_0_0_101;  // slti (Bonus 1: sign-ext, ALU = SLT)
      6'b001100: controls = 13'b1_0_1_0_0_0_0_0_0_1_100;  // andi (Bonus 1: zero-ext, ALU = AND)
      6'b001101: controls = 13'b1_0_1_0_0_0_0_0_0_1_011;  // ori  (Exp. 6:  zero-ext, ALU = OR)
      6'b000010: controls = 13'b0_0_0_0_0_0_0_1_0_0_000;  // j
      6'b000011: controls = 13'b1_0_0_0_0_0_0_1_1_0_000;  // jal  (Bonus 3: R[31] = PC+4, jump)
      default:   controls = 13'bxxxxxxxxxxxxx;            // illegal opcode
    endcase
endmodule
