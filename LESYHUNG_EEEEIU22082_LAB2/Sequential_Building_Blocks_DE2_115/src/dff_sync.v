`timescale 1ns/1ps
// dff_sync: Positive-edge D flip-flop with synchronous active-low reset (rst_n)
module dff_sync (input      clk,
                 input      rst_n,
                 input      d,
                 output reg q);
  always @(posedge clk) begin
    if (!rst_n) q <= 1'b0;
    else        q <= d;
  end
endmodule
