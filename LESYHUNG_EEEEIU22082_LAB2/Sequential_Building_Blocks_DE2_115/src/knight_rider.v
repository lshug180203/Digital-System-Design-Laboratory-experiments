`timescale 1ns/1ps
// knight_rider: Parameterized N-bit bidirectional bouncing one-hot shift register
//   Maintains strict one-hot invariant across left/right boundary reversals
module knight_rider #(parameter N = 18)
                     (input              clk,
                      input              rst_n,
                      input              en,
                      output reg [N-1:0] q);
  reg dir; // 1 = shift left towards MSB, 0 = shift right towards LSB

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      q   <= {{(N-1){1'b0}}, 1'b1};
      dir <= 1'b1;
    end else if (en) begin
      if (dir) begin
        if (q[N-1]) begin
          dir <= 1'b0;
          q   <= {1'b0, q[N-1:1]};
        end else begin
          q   <= {q[N-2:0], 1'b0};
        end
      end else begin
        if (q[0]) begin
          dir <= 1'b1;
          q   <= {q[N-2:0], 1'b0};
        end else begin
          q   <= {1'b0, q[N-1:1]};
        end
      end
    end
  end
endmodule
