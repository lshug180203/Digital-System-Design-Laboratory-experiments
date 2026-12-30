`timescale 1ns/1ps
// tb_controller_bonus: unit testbench for Bonus 1 (andi, slti) & Bonus 3 (jal, jr) controller
//   checked: {regwrite, regdst, alusrc, memwrite, memtoreg, jump, jal, jr, zeroext, pcsrc, alucontrol[2:0]}
module tb_controller_bonus;
  reg  [5:0] op, funct;
  reg        zero;
  wire       memtoreg, memwrite, pcsrc, alusrc, regdst, regwrite, jump, jal, jr, zeroext, branch;
  wire [2:0] alucontrol;
  reg  [12:0] got;
  integer errors = 0, k, n = 0;
  controller dut (.op(op), .funct(funct), .zero(zero), .memtoreg(memtoreg), .memwrite(memwrite),
                  .pcsrc(pcsrc), .alusrc(alusrc), .regdst(regdst), .regwrite(regwrite),
                  .jump(jump), .jal(jal), .jr(jr), .zeroext(zeroext),
                  .alucontrol(alucontrol), .branch(branch));
  task t(input [8*5-1:0] name, input [5:0] o, input [5:0] f, input z, input [12:0] e);
    reg bad;
    begin
      op = o; funct = f; zero = z; #1; n = n + 1;
      got = {regwrite, regdst, alusrc, memwrite, memtoreg, jump, jal, jr, zeroext, pcsrc, alucontrol};
      bad = 0;
      for (k = 0; k < 13; k = k + 1)
        if (e[k] !== 1'bx && got[k] !== e[k]) bad = 1;
      $display("%-5s z=%b -> RW=%b RD=%b AS=%b MW=%b MR=%b J=%b JAL=%b JR=%b ZE=%b PS=%b ALU=%b  %s",
               name, z, regwrite, regdst, alusrc, memwrite, memtoreg, jump, jal, jr, zeroext, pcsrc, alucontrol,
               bad ? "<-- ERROR" : "ok");
      if (bad) errors = errors + 1;
    end
  endtask
  initial begin
    //        name     op         funct      z    RW RD AS MW MR J  JL JR ZE PS ALU
    t("add",  6'b000000, 6'b100000, 0, 13'b1_1_0_0_0_0_0_0_x_0_010);
    t("sub",  6'b000000, 6'b100010, 0, 13'b1_1_0_0_0_0_0_0_x_0_110);
    t("and",  6'b000000, 6'b100100, 0, 13'b1_1_0_0_0_0_0_0_x_0_000);
    t("or",   6'b000000, 6'b100101, 0, 13'b1_1_0_0_0_0_0_0_x_0_001);
    t("slt",  6'b000000, 6'b101010, 0, 13'b1_1_0_0_0_0_0_0_x_0_111);
    t("jr",   6'b000000, 6'b001000, 0, 13'b0_x_x_0_x_x_x_1_x_x_xxx);
    t("addi", 6'b001000, 6'bxxxxxx, 0, 13'b1_0_1_0_0_0_0_0_0_0_010);
    t("slti", 6'b001010, 6'bxxxxxx, 0, 13'b1_0_1_0_0_0_0_0_0_0_111);
    t("andi", 6'b001100, 6'bxxxxxx, 0, 13'b1_0_1_0_0_0_0_0_1_0_000);
    t("ori",  6'b001101, 6'bxxxxxx, 0, 13'b1_0_1_0_0_0_0_0_1_0_001);
    t("lw",   6'b100011, 6'bxxxxxx, 0, 13'b1_0_1_0_1_0_0_0_0_0_010);
    t("sw",   6'b101011, 6'bxxxxxx, 0, 13'b0_x_1_1_x_0_0_0_0_0_010);
    t("beq",  6'b000100, 6'bxxxxxx, 0, 13'b0_x_0_0_x_0_0_0_0_0_110);
    t("beq",  6'b000100, 6'bxxxxxx, 1, 13'b0_x_0_0_x_0_0_0_0_1_110);
    t("bne",  6'b000101, 6'bxxxxxx, 0, 13'b0_x_0_0_x_0_0_0_0_1_110);
    t("bne",  6'b000101, 6'bxxxxxx, 1, 13'b0_x_0_0_x_0_0_0_0_0_110);
    t("j",    6'b000010, 6'bxxxxxx, 0, 13'b0_x_x_0_x_1_x_0_x_0_xxx);
    t("jal",  6'b000011, 6'bxxxxxx, 0, 13'b1_x_x_0_x_1_1_0_x_0_xxx);
    $display("controller (Bonus): %0d rows, %0d errors -> %s", n, errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
