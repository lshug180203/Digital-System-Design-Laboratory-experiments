// maindec: main controller of the multicycle MIPS = a Moore FSM
//   state register + next-state logic (op) + output logic (state only)
//   Lab 12 extension: supports BNE (opcode 6'b000101, state S12 BNEEX, output bne)
module maindec (input            clk, reset,
                input      [5:0] op,
                output           pcwrite, memwrite, irwrite, regwrite,
                output           alusrca, branch, bne, iord, memtoreg, regdst,
                output     [1:0] alusrcb, pcsrc,
                output     [1:0] aluop,
                output reg [3:0] state);
  // state encoding
  parameter FETCH   = 4'd0;   // S0  IR <- Mem[PC], PC <- PC + 4
  parameter DECODE  = 4'd1;   // S1  A, B <- R[rs], R[rt]; ALUOut <- BTA
  parameter MEMADR  = 4'd2;   // S2  ALUOut <- A + SignImm
  parameter MEMRD   = 4'd3;   // S3  Data <- Mem[ALUOut]
  parameter MEMWB   = 4'd4;   // S4  R[rt] <- Data
  parameter MEMWR   = 4'd5;   // S5  Mem[ALUOut] <- B
  parameter RTYPEEX = 4'd6;   // S6  ALUOut <- A op B
  parameter RTYPEWB = 4'd7;   // S7  R[rd] <- ALUOut
  parameter BEQEX   = 4'd8;   // S8  if (A == B) PC <- ALUOut
  parameter ADDIEX  = 4'd9;   // S9  ALUOut <- A + SignImm
  parameter ADDIWB  = 4'd10;  // S10 R[rt] <- ALUOut
  parameter JEX     = 4'd11;  // S11 PC <- {PC[31:28], addr, 00}
  parameter BNEEX   = 4'd12;  // S12 if (A != B) PC <- ALUOut  (Lab 12 extension)
  // opcodes
  parameter LW = 6'b100011, SW = 6'b101011, RTYPE = 6'b000000;
  parameter BEQ = 6'b000100, BNE = 6'b000101, ADDI = 6'b001000, J = 6'b000010;

  reg [3:0]  nextstate;
  reg [15:0] controls;

  // 1) state register
  always @(posedge clk or posedge reset)
    if (reset) state <= FETCH;
    else       state <= nextstate;

  // 2) next-state logic
  always @(*)
    case (state)
      FETCH:   nextstate = DECODE;
      DECODE:  case (op)
                 LW:      nextstate = MEMADR;
                 SW:      nextstate = MEMADR;
                 RTYPE:   nextstate = RTYPEEX;
                 BEQ:     nextstate = BEQEX;
                 BNE:     nextstate = BNEEX;
                 ADDI:    nextstate = ADDIEX;
                 J:       nextstate = JEX;
                 default: nextstate = 4'bx;     // illegal opcode
               endcase
      MEMADR:  nextstate = (op == LW) ? MEMRD : MEMWR;
      MEMRD:   nextstate = MEMWB;
      MEMWB:   nextstate = FETCH;
      MEMWR:   nextstate = FETCH;
      RTYPEEX: nextstate = RTYPEWB;
      RTYPEWB: nextstate = FETCH;
      BEQEX:   nextstate = FETCH;
      ADDIEX:  nextstate = ADDIWB;
      ADDIWB:  nextstate = FETCH;
      JEX:     nextstate = FETCH;
      BNEEX:   nextstate = FETCH;
      default: nextstate = 4'bx;
    endcase

  // 3) output logic (Moore: depends on the state only)
  assign {pcwrite, memwrite, irwrite, regwrite, alusrca, branch, bne, iord,
          memtoreg, regdst, alusrcb, pcsrc, aluop} = controls;
  always @(*)
    case (state)                 // pmirabnimr  bb pp aa
      FETCH:   controls = 16'b1010000000_01_00_00;
      DECODE:  controls = 16'b0000000000_11_00_00;
      MEMADR:  controls = 16'b0000100000_10_00_00;
      MEMRD:   controls = 16'b0000000100_00_00_00;
      MEMWB:   controls = 16'b0001000010_00_00_00;
      MEMWR:   controls = 16'b0100000100_00_00_00;
      RTYPEEX: controls = 16'b0000100000_00_00_10;
      RTYPEWB: controls = 16'b0001000001_00_00_00;
      BEQEX:   controls = 16'b0000110000_00_01_01;
      ADDIEX:  controls = 16'b0000100000_10_00_00;
      ADDIWB:  controls = 16'b0001000000_00_00_00;
      JEX:     controls = 16'b1000000000_00_10_00;
      BNEEX:   controls = 16'b0000101000_00_01_01;
      default: controls = 16'bx;
    endcase
endmodule
