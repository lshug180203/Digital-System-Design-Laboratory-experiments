`timescale 1ns/1ps
// tb_lab3_ex3: DE2-115 board-level testbench for Lab 3 Experiment 3 (Traffic-Light Controller)
module tb_lab3_ex3;
  reg         CLOCK_50 = 1'b0;
  reg  [3:0]  KEY;
  reg  [17:0] SW;
  wire [17:0] LEDR;
  wire [8:0]  LEDG;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer     timeout, errors = 0;

  always #10 CLOCK_50 = ~CLOCK_50;

  lab3_ex3 #(.CLK_HZ(100)) dut (
    .CLOCK_50(CLOCK_50), .KEY(KEY), .SW(SW), .LEDR(LEDR), .LEDG(LEDG),
    .HEX0(HEX0), .HEX1(HEX1), .HEX2(HEX2), .HEX3(HEX3),
    .HEX4(HEX4), .HEX5(HEX5), .HEX6(HEX6), .HEX7(HEX7)
  );

  task wait_state(input [2:0] target);
    begin
      timeout = 0;
      while (dut.st !== target && timeout < 3000) begin
        @(posedge CLOCK_50);
        timeout = timeout + 1;
      end
      if (dut.st !== target) begin
        $display("ERROR timeout waiting for state %0d", target);
        errors = errors + 1;
      end
    end
  endtask

  task check_lights(input [2:0] target);
    begin
      case (target)
        3'd0: if (dut.ns !== 3'b001 || dut.ew !== 3'b100) errors = errors + 1;
        3'd1: if (dut.ns !== 3'b010 || dut.ew !== 3'b100) errors = errors + 1;
        3'd2: if (dut.ns !== 3'b100 || dut.ew !== 3'b100) errors = errors + 1;
        3'd3: if (dut.ns !== 3'b100 || dut.ew !== 3'b001) errors = errors + 1;
        3'd4: if (dut.ns !== 3'b100 || dut.ew !== 3'b010) errors = errors + 1;
        3'd5: if (dut.ns !== 3'b100 || dut.ew !== 3'b100) errors = errors + 1;
      endcase
      if (LEDG[7] && LEDG[0]) errors = errors + 1;
    end
  endtask

  initial begin
    $dumpfile("lab3_ex3.vcd");
    $dumpvars(0, tb_lab3_ex3);
    KEY = 4'b0111; SW = 18'd0; SW[17] = 1'b1; // fast x10 mode (10 clocks/tick)
    repeat (4) @(posedge CLOCK_50); KEY[3] = 1'b1;
    repeat (3) @(posedge CLOCK_50);

    check_lights(3'd0);
    wait_state(3'd1); check_lights(3'd1); if (dut.t !== 4'd2) errors = errors + 1;
    wait_state(3'd2); check_lights(3'd2);
    wait_state(3'd3); check_lights(3'd3); if (dut.t !== 4'd8) errors = errors + 1;
    wait_state(3'd4); check_lights(3'd4);
    wait_state(3'd5); check_lights(3'd5);
    wait_state(3'd0); check_lights(3'd0);

    // Pedestrian request when NS green shows 7 -> jumps to 2 and clears LEDG[4] on yellow
    KEY[3] = 1'b0; repeat (3) @(posedge CLOCK_50); KEY[3] = 1'b1;
    timeout = 0;
    while (!(dut.st == 3'd0 && dut.t == 4'd7) && timeout < 300) begin
      @(posedge CLOCK_50); timeout = timeout + 1;
    end
    @(negedge CLOCK_50); KEY[1] = 1'b0;
    repeat (4) @(negedge CLOCK_50); KEY[1] = 1'b1;
    timeout = 0;
    while (!(dut.st == 3'd0 && dut.t == 4'd2 && LEDG[4]) && timeout < 100) begin
      @(posedge CLOCK_50); timeout = timeout + 1;
    end
    if (!(dut.st == 3'd0 && dut.t == 4'd2 && LEDG[4])) errors = errors + 1;
    wait_state(3'd1);
    if (LEDG[4] !== 1'b0) errors = errors + 1;

    $display("tb_lab3_ex3: 6 phases, lamp safety, and pedestrian shortening verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    #20 $finish;
  end
endmodule
