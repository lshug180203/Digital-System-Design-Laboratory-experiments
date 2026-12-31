`timescale 1ns/1ps
// tb_lab2_ex2: DE2-115 board-level testbench for Lab 2 Experiment 2 (4-bit ALU on DE2-115)
module tb_lab2_ex2;
  reg  [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer     errors = 0;

  lab2_ex2 dut (
    .CLOCK_50(1'b0), .KEY(4'hF), .SW(SW), .LEDR(LEDR), .LEDG(LEDG),
    .HEX0(HEX0), .HEX1(HEX1), .HEX2(HEX2), .HEX3(HEX3),
    .HEX4(HEX4), .HEX5(HEX5), .HEX6(HEX6), .HEX7(HEX7)
  );

  function [6:0] seg_of(input [3:0] x);
    begin
      case (x)
        4'h0: seg_of = 7'b1000000; 4'h1: seg_of = 7'b1111001;
        4'h2: seg_of = 7'b0100100; 4'h3: seg_of = 7'b0110000;
        4'h4: seg_of = 7'b0011001; 4'h5: seg_of = 7'b0010010;
        4'h6: seg_of = 7'b0000010; 4'h7: seg_of = 7'b1111000;
        4'h8: seg_of = 7'b0000000; 4'h9: seg_of = 7'b0010000;
        4'hA: seg_of = 7'b0001000; 4'hB: seg_of = 7'b0000011;
        4'hC: seg_of = 7'b1000110; 4'hD: seg_of = 7'b0100001;
        4'hE: seg_of = 7'b0000110; 4'hF: seg_of = 7'b0001110;
        default: seg_of = 7'b1111111;
      endcase
    end
  endfunction

  task check_board(input [3:0] aa, input [3:0] bb, input [2:0] oo,
                   input [3:0] ey, input [3:0] enf);
    begin
      SW = {7'b0, oo, bb, aa};
      #5;
      if (HEX6 !== seg_of(aa) || HEX4 !== seg_of(bb) ||
          HEX2 !== seg_of({1'b0, oo}) || HEX0 !== seg_of(ey) ||
          LEDG[3:0] !== enf || {HEX7, HEX5, HEX3, HEX1} !== {4{7'h7F}}) begin
        $display("ERROR board ALU a=%h b=%h op=%b -> LEDG=%b", aa, bb, oo, LEDG[3:0]);
        errors = errors + 1;
      end
    end
  endtask

  initial begin
    $dumpfile("lab2_ex2.vcd");
    $dumpvars(0, tb_lab2_ex2);
    check_board(4'h3, 4'h4, 3'b000, 4'h7, 4'b0000);
    check_board(4'h7, 4'h1, 3'b000, 4'h8, 4'b1100);
    check_board(4'h9, 4'h8, 3'b000, 4'h1, 4'b0110);
    check_board(4'h6, 4'h6, 3'b001, 4'h0, 4'b0011);
    check_board(4'h3, 4'h5, 3'b001, 4'hE, 4'b1000);
    check_board(4'h8, 4'h1, 3'b001, 4'h7, 4'b0110);
    check_board(4'hC, 4'hA, 3'b010, 4'h8, 4'b1000);
    check_board(4'hC, 4'hA, 3'b011, 4'hE, 4'b1000);
    check_board(4'hC, 4'hA, 3'b100, 4'h6, 4'b0000);
    check_board(4'h5, 4'h0, 3'b101, 4'hA, 4'b1000);
    check_board(4'h9, 4'h0, 3'b110, 4'h2, 4'b0010);
    check_board(4'h9, 4'h0, 3'b111, 4'h4, 4'b0010);
    $display("tb_lab2_ex2: all 12 DE2-115 board ALU rows verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
