`timescale 1ns/1ps
// tl_timer: 4-bit down-counting phase timer datapath for Lab 3 Experiment 3
//   load has priority over dec; last = (t == 4'd1) signals final second of current phase
module tl_timer (input            clk,
                 input            rst_n,
                 input            load,
                 input      [3:0] load_val,
                 input            dec,
                 output reg [3:0] t,
                 output           last);
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n)               t <= 4'd0;
    else if (load)            t <= load_val;
    else if (dec && t != 4'd0) t <= t - 4'd1;
  end

  assign last = (t == 4'd1);
endmodule
