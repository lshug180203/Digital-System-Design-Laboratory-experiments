`timescale 1ns/1ps
// tb_seq1011: Unit testbench comparing Moore (5-state) & Mealy (4-state) "1011" FSMs
//   Verifies Manual Figure 6 stream + 256-bit pseudo-random overlapping golden-model comparison
module tb_seq1011;
  reg        clk = 1'b0, rst_n = 1'b0, en = 1'b0, x = 1'b0;
  wire       z_moore, z_mealy;
  wire [2:0] st_moore;
  wire [1:0] st_mealy;
  reg  [3:0] shift4;
  reg  [7:0] prng;
  integer    i, errors = 0;

  always #5 clk = ~clk;

  seq1011_moore u_moore (.clk(clk), .rst_n(rst_n), .en(en), .x(x), .z(z_moore), .state(st_moore));
  seq1011_mealy u_mealy (.clk(clk), .rst_n(rst_n), .en(en), .x(x), .z(z_mealy), .state(st_mealy));

  task feed_bit(input b, input exp_detect);
    begin
      x = b; en = 1'b1; #2;
      // Mealy z must reflect detection BEFORE the enabling rising edge!
      if (z_mealy !== exp_detect) begin
        $display("ERROR Mealy pre-edge z=%b (exp %b) for bit=%b", z_mealy, exp_detect, b);
        errors = errors + 1;
      end
      @(posedge clk); #1;
      en = 1'b0;
      // Moore z must reflect detection AFTER the enabling rising edge!
      if (z_moore !== exp_detect) begin
        $display("ERROR Moore post-edge z=%b (exp %b) for bit=%b", z_moore, exp_detect, b);
        errors = errors + 1;
      end
      @(posedge clk); #1;
    end
  endtask

  initial begin
    $dumpfile("seq1011.vcd");
    $dumpvars(0, tb_seq1011);
    #12 rst_n = 1'b1;

    // Part 1: Directed 11-bit overlapping stream 1-0-1-1-0-1-1-1-0-1-1 (3 detections: bits 4, 7, 11)
    feed_bit(1'b1, 1'b0);
    feed_bit(1'b0, 1'b0);
    feed_bit(1'b1, 1'b0);
    feed_bit(1'b1, 1'b1); // #1 detect "1011"
    feed_bit(1'b0, 1'b0);
    feed_bit(1'b1, 1'b0);
    feed_bit(1'b1, 1'b1); // #2 overlapping detect "1011"
    feed_bit(1'b1, 1'b0);
    feed_bit(1'b0, 1'b0);
    feed_bit(1'b1, 1'b0);
    feed_bit(1'b1, 1'b1); // #3 detect "1011"

    // Part 2: Reset and run 256-bit pseudo-random stream against 4-bit sliding window golden model
    rst_n = 1'b0; #10; rst_n = 1'b1;
    shift4 = 4'b0000;
    prng   = 8'hA7;
    for (i = 0; i < 256; i = i + 1) begin
      prng = {prng[6:0], prng[7] ^ prng[5] ^ prng[4] ^ prng[3]};
      feed_bit(prng[0], (i >= 3) && ({shift4[2:0], prng[0]} == 4'b1011));
      shift4 = {shift4[2:0], prng[0]};
    end

    $display("seq1011: 11-bit manual + 256-bit random Moore/Mealy equivalence verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
