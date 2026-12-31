`timescale 1ns/1ps
// bcd_down_counter: Parameterized BCD down-counter with synchronous preset and 1-clock borrow
//   Lab 2 Section III Bonus Exercise 2 (MM:SS Countdown Timer with Alarm)
module bcd_down_counter #(parameter [3:0] MAX = 4'd9)
                         (input            clk,
                          input            rst_n,
                          input            clr,
                          input            load,
                          input      [3:0] din,
                          input            en,
                          output reg [3:0] q,
                          output           bo);
  wire [3:0] clamped_din = (din > MAX) ? MAX : din;

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n)    q <= 4'd0;
    else if (clr)  q <= 4'd0;
    else if (load) q <= clamped_din;
    else if (en) begin
      if (q == 4'd0) q <= MAX;
      else           q <= q - 4'd1;
    end
  end

  assign bo = en && (q == 4'd0);
endmodule
