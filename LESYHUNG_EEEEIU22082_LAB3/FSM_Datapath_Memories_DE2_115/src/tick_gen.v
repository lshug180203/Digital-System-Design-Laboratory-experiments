`timescale 1ns/1ps
// tick_gen: Single-clock-enable pulse generator (1-clock pulse every N cycles of CLOCK_50)
module tick_gen #(parameter integer N = 50_000_000)
                 (input      clk,
                  input      rst_n,
                  output reg tick);
  localparam integer W = (N > 1) ? $clog2(N) : 1;
  localparam [W-1:0] LIMIT = (N > 1) ? (N - 1) : 0;
  reg [W-1:0] cnt;

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      cnt  <= {W{1'b0}};
      tick <= 1'b0;
    end else if (N <= 1) begin
      cnt  <= {W{1'b0}};
      tick <= 1'b1;
    end else if (cnt == LIMIT) begin
      cnt  <= {W{1'b0}};
      tick <= 1'b1;
    end else begin
      cnt  <= cnt + {{(W-1){1'b0}}, 1'b1};
      tick <= 1'b0;
    end
  end
endmodule
