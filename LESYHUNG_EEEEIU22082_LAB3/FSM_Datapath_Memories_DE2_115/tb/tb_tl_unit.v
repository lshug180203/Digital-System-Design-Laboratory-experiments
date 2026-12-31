`timescale 1ns/1ps
// tb_tl_unit: Unit testbench for Controller (tl_fsm) + Datapath (tl_timer)
//   Verifies full 22-tick cycle (8+2+1+8+2+1), lamp mutual exclusion, pedestrian shortening (t>2),
//   and no-shortening edge case when t <= 2
module tb_tl_unit;
  reg        clk = 1'b0, rst_n = 1'b0, ped = 1'b0;
  wire       tick, load, dec, last, req;
  wire [3:0] t, load_val;
  wire [2:0] ns, ew, state;
  integer    cyc, ticks = 0, errors = 0;

  always #5 clk = ~clk;

  tick_gen #(.N(4)) u_tick (.clk(clk), .rst_n(rst_n), .tick(tick));
  tl_timer          u_dp   (.clk(clk), .rst_n(rst_n), .load(load), .load_val(load_val), .dec(dec), .t(t), .last(last));
  tl_fsm            u_fsm  (.clk(clk), .rst_n(rst_n), .tick(tick), .ped(ped), .t(t), .last(last),
                            .load(load), .load_val(load_val), .dec(dec),
                            .ns(ns), .ew(ew), .state(state), .req(req));

  // Continuous safety monitor: exactly 1 lamp per road, never simultaneous non-red on NS and EW!
  always @(posedge clk) begin
    if (rst_n && u_fsm.started) begin
      if ((ns[2] + ns[1] + ns[0] != 1) || (ew[2] + ew[1] + ew[0] != 1)) begin
        $display("ERROR lamp one-hot violated: ns=%b ew=%b", ns, ew);
        errors = errors + 1;
      end
      if ((ns != 3'b100) && (ew != 3'b100)) begin
        $display("ERROR safety hazard: both NS=%b and EW=%b non-red!", ns, ew);
        errors = errors + 1;
      end
    end
  end

  // Global watchdog so phase-lock bugs fail deterministically instead of hanging
  initial begin
    #10000;
    $display("ERROR watchdog timeout: traffic light stuck in state=%0d t=%0d req=%b", state, t, req);
    $finish;
  end

  initial begin
    $dumpfile("tl_unit.vcd");
    $dumpvars(0, tb_tl_unit);
    #12 rst_n = 1'b1;

    // 1. Run one full unperturbed cycle: 8 + 2 + 1 + 8 + 2 + 1 = 22 ticks
    while (ticks < 22) begin
      @(posedge clk); #1;
      if (tick) ticks = ticks + 1;
    end
    @(posedge clk); #1;
    if (state !== 3'd0 || t !== 4'd8) begin
      $display("ERROR after 22 ticks: state=%0d t=%0d (expected NS_G=0, t=8)", state, t);
      errors = errors + 1;
    end

    // 2. Pedestrian press when t == 7 (> 2) -> shortens to t == 2 on next tick!
    while (!(state == 3'd0 && t == 4'd7)) @(posedge clk);
    ped = 1'b1; @(posedge clk); #1; ped = 1'b0;
    if (req !== 1'b1) errors = errors + 1;
    while (!tick) @(posedge clk);
    @(posedge clk); #1;
    if (t !== 4'd2) begin
      $display("ERROR pedestrian shortening failed: t=%0d (expected 2)", t);
      errors = errors + 1;
    end

    // 3. Wait for EW_G (state 3) and t == 2, then press ped -> must NOT reload 2 (finishes in 2 ticks)
    while (!(state == 3'd3 && t == 4'd2)) @(posedge clk);
    ped = 1'b1; @(posedge clk); #1; ped = 1'b0;
    for (cyc = 0; cyc < 10; cyc = cyc + 1) @(posedge clk);
    #1;
    if (state !== 3'd4 || req !== 1'b0) begin
      $display("ERROR t<=2 edge case failed: state=%0d req=%b", state, req);
      errors = errors + 1;
    end

    $display("tl_unit: 22-tick full cycle, lamp safety, and pedestrian edge cases verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
