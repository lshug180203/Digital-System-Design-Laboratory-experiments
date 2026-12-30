`timescale 1ns/1ps
// datapath: PC logic, register file, ALU and the multiplexers
//   en = 1: the processor executes one instruction per clock (simulation: en = 1 always)
//   en = 0: the PC and the register file hold - used by the board for single-step / slow run
module datapath (input         clk, reset, en,
                 input         memtoreg, pcsrc,
                 input         alusrc, regdst,
                 input         regwrite, jump,
                 input  [2:0]  alucontrol,
                 output        zero,
                 output [31:0] pc,
                 input  [31:0] instr,
                 output [31:0] aluout, writedata,
                 input  [31:0] readdata,
                 input  [4:0]  dbg_ra,          // debug read port (board display)
                 output [31:0] dbg_rd);
  wire [4:0]  writereg;
  wire [31:0] pcnext, pcnextbr, pcplus4, pcbranch;
  wire [31:0] signimm, signimmsh;
  wire [31:0] srca, srcb;
  wire [31:0] result;

  // ---- Step A: fetch - PC register and PC + 4 ---------------------------------
  flopenr #(32) pcreg  (.clk(clk), .reset(reset), .en(en), .d(pcnext), .q(pc));
  adder         pcadd1 (.a(pc), .b(32'd4), .y(pcplus4));

  // TODO: Step B: rf (we3 = regwrite & en), wrmux, se, srcbmux, alu
  // TODO: Step C: resmux
  // TODO: Step D: immsh, pcadd2, pcbrmux, pcmux  (Figure 3; use the wire names declared above)
endmodule
