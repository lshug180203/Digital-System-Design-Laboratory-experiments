`timescale 1ns/1ps
// hex7seg: 4-bit hexadecimal to active-low 7-segment decoder (seg[6:0] = {g,f,e,d,c,b,a})
//   Active-low common-anode encoding for Terasic DE2-115 HEX7..HEX0 (0 = segment ON)
module hex7seg (input      [3:0] hex,
                output reg [6:0] seg);
  always @(*) begin
    case (hex)
      4'h0:    seg = 7'b1000000;
      4'h1:    seg = 7'b1111001;
      4'h2:    seg = 7'b0100100;
      4'h3:    seg = 7'b0110000;
      4'h4:    seg = 7'b0011001;
      4'h5:    seg = 7'b0010010;
      4'h6:    seg = 7'b0000010;
      4'h7:    seg = 7'b1111000;
      4'h8:    seg = 7'b0000000;
      4'h9:    seg = 7'b0010000;
      4'hA:    seg = 7'b0001000;
      4'hB:    seg = 7'b0000011; // lowercase b (distinguishable from 8)
      4'hC:    seg = 7'b1000110;
      4'hD:    seg = 7'b0100001; // lowercase d (distinguishable from 0)
      4'hE:    seg = 7'b0000110;
      4'hF:    seg = 7'b0001110;
      default: seg = 7'b1111111; // blank (prevents latch inference)
    endcase
  end
endmodule
