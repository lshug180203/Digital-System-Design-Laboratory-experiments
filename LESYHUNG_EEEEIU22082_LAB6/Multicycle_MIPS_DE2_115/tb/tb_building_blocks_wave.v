// tb_building_blocks_wave: LAB 1 & LAB 2 combined self-checking testbench
//   Exercises mux4, signext, sl2, and flopenr in a concise, readable sequence
//   for WF01 (Building Blocks) alongside the exhaustive unit testbenches.
module tb_building_blocks_wave;
  reg         clk = 0, reset = 1, en = 0;
  reg  [31:0] d = 32'h00000000;
  wire [31:0] q;

  reg  [31:0] d0 = 32'h1111_0000, d1 = 32'h2222_0001;
  reg  [31:0] d2 = 32'h3333_0002, d3 = 32'h4444_0003;
  reg  [1:0]  sel = 2'b00;
  wire [31:0] mux_y;

  reg  [15:0] imm = 16'h0000;
  wire [31:0] signimm, signimm_sl2;

  integer errors = 0;

  flopenr #(32) u_reg  (clk, reset, en, d, q);
  mux4    #(32) u_mux4 (d0, d1, d2, d3, sel, mux_y);
  signext       u_se   (imm, signimm);
  sl2           u_sl2  (signimm, signimm_sl2);

  always #5 clk = ~clk;

  task chk(input [31:0] got, input [31:0] exp, input [8*16-1:0] tag);
    if (got !== exp) begin
      $display("ERROR %0s: got=%h exp=%h at %0t", tag, got, exp, $time);
      errors = errors + 1;
    end
  endtask

  initial begin
    $dumpfile("building_blocks_wave.vcd");
    $dumpvars(0, tb_building_blocks_wave);

    // Cycle 0: async reset active, mux sel=00, imm=+5
    reset = 1; en = 1; d = 32'h0000_0004; sel = 2'b00; imm = 16'h0005;
    #8;
    chk(q, 32'h0000_0000, "rst_q");
    chk(mux_y, d0, "mux_s0");
    chk(signimm, 32'h0000_0005, "se_pos");
    chk(signimm_sl2, 32'h0000_0014, "sl2_pos");

    // Cycle 1: release reset, load d=4 on posedge at 15ns, mux sel=01, imm=-9 (0xfff7)
    #4 reset = 0; sel = 2'b01; imm = 16'hfff7;
    @(posedge clk); #1;
    chk(q, 32'h0000_0004, "load_4");
    chk(mux_y, d1, "mux_s1");
    chk(signimm, 32'hffff_fff7, "se_neg");
    chk(signimm_sl2, 32'hffff_ffdc, "sl2_neg");

    // Cycle 2: en=0 hold while d changes to 0x0000_0008, mux sel=10, imm=0x8000 (-32768)
    en = 0; d = 32'h0000_0008; sel = 2'b10; imm = 16'h8000;
    @(posedge clk); #1;
    chk(q, 32'h0000_0004, "hold_en0");
    chk(mux_y, d2, "mux_s2");
    chk(signimm, 32'hffff_8000, "se_min");
    chk(signimm_sl2, 32'hfffe_0000, "sl2_min");

    // Cycle 3: en=0 still holds, mux sel=11, imm=0x7fff (+32767)
    sel = 2'b11; imm = 16'h7fff;
    @(posedge clk); #1;
    chk(q, 32'h0000_0004, "hold2_en0");
    chk(mux_y, d3, "mux_s3");
    chk(signimm, 32'h0000_7fff, "se_max");
    chk(signimm_sl2, 32'h0001_fffc, "sl2_max");

    // Cycle 4: en=1 loads 0x0000_0008, mux sel=10, imm=0x0054
    en = 1; sel = 2'b10; imm = 16'h0054;
    @(posedge clk); #1;
    chk(q, 32'h0000_0008, "load_8");

    // Mid-cycle async reset at 52ns clears q immediately
    #6 reset = 1; #1;
    chk(q, 32'h0000_0000, "async_rst");

    #4;
    $display("building_blocks_wave: %0d errors -> %s", errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
