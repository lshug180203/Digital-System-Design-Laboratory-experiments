`timescale 1ns/1ps
// tb_tick_bcd: Unit testbench for tick_gen #(4) and cascaded bcd_counter (ones MAX=9, tens MAX=5)
//   Directly reproduces Manual Figure 5 and proves co = en && (q == MAX) is 1 clock wide
module tb_tick_bcd;
  reg        clk = 1'b0, rst_n = 1'b0, clr = 1'b0, run = 1'b1;
  wire       tick, co0, co1;
  wire [3:0] s0, s1;
  integer    cyc, co0_pulses = 0, errors = 0;

  always #5 clk = ~clk;

  tick_gen    #(.N(4))       u_tick (.clk(clk), .rst_n(rst_n), .tick(tick));
  bcd_counter #(.MAX(4'd9))  u_ones (.clk(clk), .rst_n(rst_n), .clr(clr), .en(tick & run), .q(s0), .co(co0));
  bcd_counter #(.MAX(4'd5))  u_tens (.clk(clk), .rst_n(rst_n), .clr(clr), .en(co0),        .q(s1), .co(co1));

  initial begin
    $dumpfile("tick_bcd.vcd");
    $dumpvars(0, tb_tick_bcd);
    #12 rst_n = 1'b1;

    // Run 60 ticks * 4 clocks + 1 pipeline clock for registered tick = 241 clock cycles -> 00..59 -> 00 wrap
    for (cyc = 0; cyc < 241; cyc = cyc + 1) begin
      @(posedge clk);
      #1;
      if (co0) begin
        co0_pulses = co0_pulses + 1;
        // Verify co0 is NEVER high when tick is low!
        if (!tick) begin
          $display("ERROR: co0 asserted while tick=0 (missing en gating!)");
          errors = errors + 1;
        end
      end
    end

    if (s1 !== 4'd0 || s0 !== 4'd0) begin
      $display("ERROR after 60 ticks: got %0d%0d (expected 00)", s1, s0);
      errors = errors + 1;
    end
    if (co0_pulses !== 6) begin
      $display("ERROR co0_pulses=%0d (expected exactly 6 single-clock pulses)", co0_pulses);
      errors = errors + 1;
    end

    // Advance to 14, then test synchronous clear
    for (cyc = 0; cyc < 56; cyc = cyc + 1) @(posedge clk);
    #1;
    if (s1 !== 4'd1 || s0 !== 4'd4) errors = errors + 1;
    clr = 1'b1; @(posedge clk); #1; clr = 1'b0;
    if (s1 !== 4'd0 || s0 !== 4'd0) errors = errors + 1;

    #10;
    $display("tick_bcd: 60-second wrap + 1-clock carry pulse verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
