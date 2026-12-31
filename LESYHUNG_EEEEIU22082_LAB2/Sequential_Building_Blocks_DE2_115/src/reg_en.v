`timescale 1ns/1ps
// reg_en: Parameterized N-bit register with synchronous load enable and async active-low reset
module reg_en #(parameter N = 8)
               (input              clk,
                input              rst_n,
                input              en,
                input      [N-1:0] d,
                output reg [N-1:0] q);
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n)  q <= {N{1'b0}};
    else if (en) q <= d;
  end
endmodule
