`timescale 1ns/1ps
// dff_async: Positive-edge D flip-flop with asynchronous active-low reset (rst_n)
module dff_async (input      clk,
                  input      rst_n,
                  input      d,
                  output reg q);
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) q <= 1'b0;
    else        q <= d;
  end
endmodule
