// controller: main FSM + ALU decoder + PC-enable logic
module controller (input        clk, reset,
                   input  [5:0] op, funct,
                   input        zero,
                   output       pcen, memwrite, irwrite, regwrite,
                   output       alusrca, iord, memtoreg, regdst,
                   output [1:0] alusrcb, pcsrc,
                   output [2:0] alucontrol);
  wire [1:0] aluop;
  wire       branch, bne, pcwrite;
  /* verilator lint_off UNUSEDSIGNAL */
  wire [3:0] state;                          // for debugging / testbenches only
  /* verilator lint_on UNUSEDSIGNAL */
  maindec md (clk, reset, op, pcwrite, memwrite, irwrite, regwrite,
              alusrca, branch, bne, iord, memtoreg, regdst,
              alusrcb, pcsrc, aluop, state);
  aludec  ad (funct, aluop, alucontrol);
  assign pcen = pcwrite | (branch & zero) | (bne & ~zero);   // fetch, j, beq taken, bne taken
endmodule
