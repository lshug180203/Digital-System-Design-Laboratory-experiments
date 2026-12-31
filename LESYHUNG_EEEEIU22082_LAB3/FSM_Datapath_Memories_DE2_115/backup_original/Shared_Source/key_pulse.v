// Two-flop synchronizer plus falling-edge detector for active-low KEY inputs.
// Reset value 1 represents the released button.
module key_pulse(input clk, input rst_n, input key_n,
                 output pulse, output pressed);
  reg s1, s2, s3;
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      s1 <= 1'b1;
      s2 <= 1'b1;
      s3 <= 1'b1;
    end else begin
      s1 <= key_n;
      s2 <= s1;
      s3 <= s2;
    end
  end
  assign pressed = ~s2;
  assign pulse   = s3 & ~s2;
endmodule
