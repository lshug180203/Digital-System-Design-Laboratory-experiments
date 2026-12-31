`timescale 1ns/1ps
// lfsr8: 8-bit Fibonacci LFSR with maximal-length polynomial x^8 + x^6 + x^5 + x^4 + 1
//   Visits all 255 non-zero states; rejects all-zero lock-up seed (0x00 -> 0x01)
module lfsr8 (input            clk,
              input            rst_n,
              input            en,
              input            load,
              input      [7:0] seed,
              output reg [7:0] q);
  wire fb = q[7] ^ q[5] ^ q[4] ^ q[3];

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n)     q <= 8'h01;
    else if (load)  q <= (seed == 8'h00) ? 8'h01 : seed;
    else if (en)    q <= {q[6:0], fb};
  end
endmodule
