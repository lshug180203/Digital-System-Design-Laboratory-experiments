`timescale 1ns/1ps
// key_pulse: 2-FF metastability synchronizer + falling-edge detector for active-low push-buttons
//   s1, s2 synchronize asynchronous key_n into CLOCK_50; s3 stores previous synchronized level;
//   pulse = s3 & ~s2 asserts for strictly 1 clock period per button press (1 -> 0 transition)
module key_pulse (input  clk,
                  input  rst_n,
                  input  key_n,
                  output pulse,
                  output pressed);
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
