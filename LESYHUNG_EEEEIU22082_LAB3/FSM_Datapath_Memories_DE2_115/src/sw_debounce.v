`timescale 1ns/1ps
// sw_debounce: 2-FF metastability synchronizer + stability counter + rising-edge detector
//   Lab 3 Section III Bonus Exercise 1 (10 ms switch debouncer: STABLE_CLKS = 500_000 at 50 MHz)
module sw_debounce #(parameter integer STABLE_CLKS = 500_000)
                    (input      clk,
                     input      rst_n,
                     input      sw_in,
                     output reg clean,
                     output     rise_pulse);
  localparam integer W = (STABLE_CLKS > 1) ? $clog2(STABLE_CLKS) : 1;
  localparam [W-1:0] LIMIT = (STABLE_CLKS > 1) ? (STABLE_CLKS - 1) : 0;

  reg         s1, s2, prev_clean;
  reg [W-1:0] cnt;

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      s1         <= 1'b0;
      s2         <= 1'b0;
      clean      <= 1'b0;
      prev_clean <= 1'b0;
      cnt        <= {W{1'b0}};
    end else begin
      s1         <= sw_in;
      s2         <= s1;
      prev_clean <= clean;
      if (s2 == clean) begin
        cnt <= {W{1'b0}};
      end else if (cnt == LIMIT) begin
        clean <= s2;
        cnt   <= {W{1'b0}};
      end else begin
        cnt <= cnt + {{(W-1){1'b0}}, 1'b1};
      end
    end
  end

  assign rise_pulse = clean & ~prev_clean;
endmodule
