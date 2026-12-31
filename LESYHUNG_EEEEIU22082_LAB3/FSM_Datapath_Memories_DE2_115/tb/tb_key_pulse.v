`timescale 1ns/1ps
// tb_key_pulse: Unit testbench for 2-FF synchronizer + falling-edge pulse detector (key_pulse)
module tb_key_pulse;
  reg  clk = 1'b0, rst_n = 1'b0, key_n = 1'b1;
  wire pulse, pressed;
  integer cyc, pulse_cnt = 0, errors = 0;

  always #10 clk = ~clk; // 50 MHz (20 ns period)

  key_pulse dut (.clk(clk), .rst_n(rst_n), .key_n(key_n), .pulse(pulse), .pressed(pressed));

  initial begin
    $dumpfile("key_pulse.vcd");
    $dumpvars(0, tb_key_pulse);

    #25 rst_n = 1'b1;
    if (pulse !== 1'b0 || pressed !== 1'b0) errors = errors + 1;

    // Press #1 (asynchronous mid-cycle press held for 8 clocks) -> must produce EXACTLY 1 pulse!
    #13 key_n = 1'b0;
    for (cyc = 0; cyc < 10; cyc = cyc + 1) begin
      @(posedge clk); #1;
      if (pulse) begin
        pulse_cnt = pulse_cnt + 1;
        if (!pressed) errors = errors + 1;
      end
    end
    key_n = 1'b1;
    for (cyc = 0; cyc < 5; cyc = cyc + 1) begin
      @(posedge clk); #1;
      if (pulse) pulse_cnt = pulse_cnt + 1;
    end
    if (pulse_cnt !== 1) begin
      $display("ERROR Press #1 produced %0d pulses (expected 1)", pulse_cnt);
      errors = errors + 1;
    end

    // Press #2 (short 3-clock press) -> total pulses must become 2
    #7 key_n = 1'b0;
    for (cyc = 0; cyc < 4; cyc = cyc + 1) begin
      @(posedge clk); #1;
      if (pulse) pulse_cnt = pulse_cnt + 1;
    end
    key_n = 1'b1;
    for (cyc = 0; cyc < 5; cyc = cyc + 1) begin
      @(posedge clk); #1;
      if (pulse) pulse_cnt = pulse_cnt + 1;
    end
    if (pulse_cnt !== 2 || pressed !== 1'b0) begin
      $display("ERROR Press #2 total pulses=%0d pressed=%b", pulse_cnt, pressed);
      errors = errors + 1;
    end

    $display("key_pulse: 2-FF sync & 1-clock falling-edge pulse verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
