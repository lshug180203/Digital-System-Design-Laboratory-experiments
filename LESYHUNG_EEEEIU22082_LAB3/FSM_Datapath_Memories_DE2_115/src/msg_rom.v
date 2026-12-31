`timescale 1ns/1ps
// msg_rom: 32 x 7 synchronous-read message ROM for Lab 3 Experiment 4
//   Message (28 chars): "HELLO dSd LAb3 - " + 8-digit STUDENT_ID (00022082 for EEEEIU22082) + "   "
module msg_rom #(parameter [31:0] STUDENT_ID = 32'h00022082)
                (input            clk,
                 input      [4:0] addr,
                 output reg [6:0] q);
  localparam [6:0] BL   = 7'b1111111, DASH = 7'b0111111,
                   cH   = 7'b0001001, cE   = 7'b0000110,
                   cL   = 7'b1000111, cO   = 7'b1000000,
                   cd   = 7'b0100001, cS   = 7'b0010010,
                   cA   = 7'b0001000, cb   = 7'b0000011,
                   c3   = 7'b0110000;

  function [6:0] digit_seg(input [3:0] d);
    begin
      case (d)
        4'h0: digit_seg = 7'b1000000; 4'h1: digit_seg = 7'b1111001;
        4'h2: digit_seg = 7'b0100100; 4'h3: digit_seg = 7'b0110000;
        4'h4: digit_seg = 7'b0011001; 4'h5: digit_seg = 7'b0010010;
        4'h6: digit_seg = 7'b0000010; 4'h7: digit_seg = 7'b1111000;
        4'h8: digit_seg = 7'b0000000; 4'h9: digit_seg = 7'b0010000;
        4'hA: digit_seg = 7'b0001000; 4'hB: digit_seg = 7'b0000011;
        4'hC: digit_seg = 7'b1000110; 4'hD: digit_seg = 7'b0100001;
        4'hE: digit_seg = 7'b0000110;
        default: digit_seg = 7'b0001110;
      endcase
    end
  endfunction

  always @(posedge clk) begin
    case (addr)
      5'd0:  q <= cH;
      5'd1:  q <= cE;
      5'd2:  q <= cL;
      5'd3:  q <= cL;
      5'd4:  q <= cO;
      5'd5:  q <= BL;
      5'd6:  q <= cd;
      5'd7:  q <= cS;
      5'd8:  q <= cd;
      5'd9:  q <= BL;
      5'd10: q <= cL;
      5'd11: q <= cA;
      5'd12: q <= cb;
      5'd13: q <= c3;
      5'd14: q <= BL;
      5'd15: q <= DASH;
      5'd16: q <= BL;
      5'd17: q <= digit_seg(STUDENT_ID[31:28]);
      5'd18: q <= digit_seg(STUDENT_ID[27:24]);
      5'd19: q <= digit_seg(STUDENT_ID[23:20]);
      5'd20: q <= digit_seg(STUDENT_ID[19:16]);
      5'd21: q <= digit_seg(STUDENT_ID[15:12]);
      5'd22: q <= digit_seg(STUDENT_ID[11:8]);
      5'd23: q <= digit_seg(STUDENT_ID[7:4]);
      5'd24: q <= digit_seg(STUDENT_ID[3:0]);
      5'd25, 5'd26, 5'd27: q <= BL;
      default: q <= BL;
    endcase
  end
endmodule
