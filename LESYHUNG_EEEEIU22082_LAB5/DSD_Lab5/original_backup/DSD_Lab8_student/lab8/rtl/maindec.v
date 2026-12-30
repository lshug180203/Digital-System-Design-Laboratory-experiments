`timescale 1ns/1ps
// maindec: main decoder - opcode -> control signals
//   controls = {regwrite, regdst, alusrc, branch, memwrite, memtoreg, jump, aluop[1:0]}
module maindec (input  [5:0] op,
                output       memtoreg, memwrite, branch, alusrc,
                output       regdst, regwrite, jump,
                output [1:0] aluop);
  reg [8:0] controls;
  assign {regwrite, regdst, alusrc, branch, memwrite,
          memtoreg, jump, aluop} = controls;
  always @(*)
    case (op)
      6'b000000: controls = 9'b110000010;  // R-type
      // TODO: add the rows for lw, sw, beq, addi and j (Table 8 of the manual)
      default:   controls = 9'bxxxxxxxxx;  // illegal opcode
    endcase
endmodule
