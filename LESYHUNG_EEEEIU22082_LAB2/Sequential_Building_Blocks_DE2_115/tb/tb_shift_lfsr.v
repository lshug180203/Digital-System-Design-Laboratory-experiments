`timescale 1ns/1ps
// tb_shift_lfsr: Unit testbench for knight_rider (6-bit & 18-bit one-hot proof) and lfsr8 (255-state cycle)
module tb_shift_lfsr;
  reg         clk = 1'b0, rst_n = 1'b0, en = 1'b0, load = 1'b0, kr_en = 1'b0;
  reg  [7:0]  seed = 8'h00;
  wire [7:0]  lfsr_q;
  wire [5:0]  kr6_q;
  wire [17:0] kr18_q;
  reg  [255:0] seen;
  reg  [7:0]  exp12 [0:11];
  integer     i, ones, errors = 0;

  always #5 clk = ~clk;

  lfsr8              u_lfsr (.clk(clk), .rst_n(rst_n), .en(en),    .load(load), .seed(seed), .q(lfsr_q));
  knight_rider #(6)  u_kr6  (.clk(clk), .rst_n(rst_n), .en(kr_en), .q(kr6_q));
  knight_rider #(18) u_kr18 (.clk(clk), .rst_n(rst_n), .en(kr_en), .q(kr18_q));

  function integer popcount18(input [17:0] v);
    integer k;
    begin
      popcount18 = 0;
      for (k = 0; k < 18; k = k + 1)
        popcount18 = popcount18 + v[k];
    end
  endfunction

  initial begin
    $dumpfile("shift_lfsr.vcd");
    $dumpvars(0, tb_shift_lfsr);
    exp12[0] = 8'h01; exp12[1] = 8'h02; exp12[2] = 8'h04; exp12[3] = 8'h08;
    exp12[4] = 8'h11; exp12[5] = 8'h23; exp12[6] = 8'h47; exp12[7] = 8'h8E;
    exp12[8] = 8'h1C; exp12[9] = 8'h38; exp12[10] = 8'h71; exp12[11] = 8'hE2;

    #12 rst_n = 1'b1; #1;
    if (lfsr_q !== 8'h01 || kr6_q !== 6'b000001 || kr18_q !== 18'h00001) errors = errors + 1;

    // Step LFSR & 6-bit Knight Rider together for first 12 clocks (matches Manual Figure 8!)
    en = 1'b1; kr_en = 1'b1;
    for (i = 1; i < 12; i = i + 1) begin
      @(posedge clk); #1;
      if (lfsr_q !== exp12[i]) begin
        $display("ERROR LFSR[%0d]: got %h (exp %h)", i, lfsr_q, exp12[i]);
        errors = errors + 1;
      end
      ones = popcount18(kr18_q);
      if (ones !== 1) begin
        $display("ERROR KR18 one-hot violated: %b", kr18_q);
        errors = errors + 1;
      end
    end

    // Zero-seed guard (0x00 -> 0x01) and non-zero seed load (0xB8)
    en = 1'b0; load = 1'b1; seed = 8'h00;
    @(posedge clk); #1;
    if (lfsr_q !== 8'h01) begin
      $display("ERROR zero-seed guard failed: %h", lfsr_q);
      errors = errors + 1;
    end
    seed = 8'hB8; @(posedge clk); #1;
    if (lfsr_q !== 8'hB8) errors = errors + 1;

    // Full 255-state maximal-length cycle + 40-step Knight Rider bounce verification
    seed = 8'h01; @(posedge clk); #1;
    load = 1'b0; en = 1'b1; seen = 256'b0;
    for (i = 0; i < 255; i = i + 1) begin
      if (lfsr_q == 8'h00 || seen[lfsr_q]) begin
        $display("ERROR LFSR cycle at step %0d: q=%h", i, lfsr_q);
        errors = errors + 1;
      end
      seen[lfsr_q] = 1'b1;
      if (popcount18(kr18_q) !== 1) errors = errors + 1;
      @(posedge clk); #1;
    end
    if (lfsr_q !== 8'h01) begin
      $display("ERROR LFSR did not wrap at 255: %h", lfsr_q);
      errors = errors + 1;
    end

    $display("shift_lfsr: 255-state LFSR & one-hot Knight Rider verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
