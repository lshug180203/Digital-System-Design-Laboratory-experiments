`timescale 1ns/1ps
// tb_hex7seg: Exhaustive 16-digit active-low truth-table verification for hex7seg
module tb_hex7seg;
  reg  [3:0] hex;
  wire [6:0] seg;
  reg  [6:0] exp_seg;
  integer    i, errors = 0;

  hex7seg dut (.hex(hex), .seg(seg));

  function [6:0] ref_seg(input [3:0] h);
    begin
      case (h)
        4'h0: ref_seg = 7'b1000000; 4'h1: ref_seg = 7'b1111001;
        4'h2: ref_seg = 7'b0100100; 4'h3: ref_seg = 7'b0110000;
        4'h4: ref_seg = 7'b0011001; 4'h5: ref_seg = 7'b0010010;
        4'h6: ref_seg = 7'b0000010; 4'h7: ref_seg = 7'b1111000;
        4'h8: ref_seg = 7'b0000000; 4'h9: ref_seg = 7'b0010000;
        4'hA: ref_seg = 7'b0001000; 4'hB: ref_seg = 7'b0000011;
        4'hC: ref_seg = 7'b1000110; 4'hD: ref_seg = 7'b0100001;
        4'hE: ref_seg = 7'b0000110; 4'hF: ref_seg = 7'b0001110;
        default: ref_seg = 7'b1111111;
      endcase
    end
  endfunction

  initial begin
    $dumpfile("hex7seg.vcd");
    $dumpvars(0, tb_hex7seg);
    for (i = 0; i < 16; i = i + 1) begin
      hex     = i[3:0];
      exp_seg = ref_seg(i[3:0]);
      #5;
      if (seg !== exp_seg) begin
        $display("ERROR hex=%h: seg=%b (expected %b)", hex, seg, exp_seg);
        errors = errors + 1;
      end
    end
    $display("hex7seg: 16 exhaustive digits, %0d errors -> %s", errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
