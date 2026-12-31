`timescale 1ns/1ps
// tb_lab2_ex1: DE2-115 board-level testbench for Lab 2 Experiment 1
//   Verifies default STUDENT_ID = 16'h2082 (EEEEIU22082) on HEX7..HEX4, SW[15:0] on HEX3..HEX0,
//   SW[17] display blanking, and LEDR = SW monitor
module tb_lab2_ex1;
  reg  [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer     errors = 0;

  lab2_ex1 dut (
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

  task check_hex4(input [15:0] exp_sw_hex, input blank);
    begin
      if ({HEX7, HEX6, HEX5, HEX4} !== {seg_of(4'h2), seg_of(4'h0), seg_of(4'h8), seg_of(4'h2)}) begin
        $display("ERROR Student ID HEX7..4 mismatch");
        errors = errors + 1;
      end
      if (blank) begin
        if ({HEX3, HEX2, HEX1, HEX0} !== {4{7'h7F}}) begin
          $display("ERROR SW17 blanking failed");
          errors = errors + 1;
        end
      end else begin
        if ({HEX3, HEX2, HEX1, HEX0} !== {seg_of(exp_sw_hex[15:12]), seg_of(exp_sw_hex[11:8]),
                                          seg_of(exp_sw_hex[7:4]),   seg_of(exp_sw_hex[3:0])}) begin
          $display("ERROR HEX3..0 mismatch for %h", exp_sw_hex);
          errors = errors + 1;
        end
      end
      if (LEDR !== SW || LEDG !== 9'b0) errors = errors + 1;
    end
  endtask

  initial begin
    $dumpfile("lab2_ex1.vcd");
    $dumpvars(0, tb_lab2_ex1);
    SW = 18'h00000; #10; check_hex4(16'h0000, 1'b0);
    SW = 18'h01234; #10; check_hex4(16'h1234, 1'b0);
    SW = 18'h0ABCD; #10; check_hex4(16'hABCD, 1'b0);
    SW = 18'h00F96; #10; check_hex4(16'h0F96, 1'b0);
    SW = 18'h2ABCD; #10; check_hex4(16'hABCD, 1'b1);
    SW = 18'h02082; #10; check_hex4(16'h2082, 1'b0);
    $display("tb_lab2_ex1: Student ID 2082 + manual steps 1-5 verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
