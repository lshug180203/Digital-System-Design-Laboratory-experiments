// tb_bne_edge_and_fpga: LAB 12 - extended verification of:
//   1) top_de2_115 executing prog/bne_fpga/memfile.dat in STEP + RUN modes (done=1, 97 cyc)
//   2) lab_demos #(9) verifying BNE opcode (6'b000101) transitions S0->S1->S12->S0
//   3) Controller + ALU BNE edge cases: $0==$0 not taken, 0x80000000!=0x7FFFFFFF (signed ovf)
//      taken, and 0x80000000==0x80000000 not taken.
module tb_bne_edge_and_fpga;
  // ---- Part 1: DE2-115 top running prog/bne_fpga/memfile.dat ----
  reg         CLOCK_50 = 0;
  reg  [1:0]  KEY = 2'b10;      // active-low: KEY[0]=reset, KEY[1]=step
  reg  [17:0] SW  = 18'b0;
  wire [17:0] LEDR;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;

  top_de2_115 dut (CLOCK_50, KEY, SW, LEDR, HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7);
  defparam dut.board.DIV     = 2;
  defparam dut.board.DB      = 2;
  defparam dut.board.MEMFILE = "../prog/bne_fpga/memfile.dat";

  // ---- Part 2: lab_demos #(9) BNE check ----
  reg         d_rst = 1, d_step = 0;
  reg  [9:0]  d_sw = 10'b0;
  wire [9:0]  d_led;
  wire [15:0] d_hex;
  lab_demos #(9) u_lab9 (CLOCK_50, d_rst, d_step, d_sw, d_led, d_hex);

  // ---- Part 3: Controller + ALU BNE edge cases (signed overflow sub != 0) ----
  reg         e_clk = 0, e_rst = 1;
  reg  [5:0]  e_op = 6'b000101, e_funct = 6'b0;
  reg  [31:0] e_a = 32'b0, e_b = 32'b0;
  wire [31:0] e_res;
  wire        e_zero, e_pcen, e_mw, e_irw, e_rw, e_srca, e_iord, e_m2r, e_rdst;
  wire [1:0]  e_srcb, e_pcsrc;
  wire [2:0]  e_aluctl;
  alu        u_ealu (e_a, e_b, e_aluctl, e_res, e_zero);
  controller u_ectl (e_clk, e_rst, e_op, e_funct, e_zero,
                     e_pcen, e_mw, e_irw, e_rw, e_srca, e_iord, e_m2r, e_rdst,
                     e_srcb, e_pcsrc, e_aluctl);

  integer errors = 0, i;

  always #10 CLOCK_50 = ~CLOCK_50;
  always #5  e_clk    = ~e_clk;

  function [6:0] seg7(input [3:0] h);
    case (h)
      4'h0: seg7 = 7'b1000000; 4'h1: seg7 = 7'b1111001;
      4'h2: seg7 = 7'b0100100; 4'h3: seg7 = 7'b0110000;
      4'h4: seg7 = 7'b0011001; 4'h5: seg7 = 7'b0010010;
      4'h6: seg7 = 7'b0000010; 4'h7: seg7 = 7'b1111000;
      4'h8: seg7 = 7'b0000000; 4'h9: seg7 = 7'b0010000;
      4'hA: seg7 = 7'b0001000; 4'hB: seg7 = 7'b0000011;
      4'hC: seg7 = 7'b1000110; 4'hD: seg7 = 7'b0100001;
      4'hE: seg7 = 7'b0000110; default: seg7 = 7'b0001110;
    endcase
  endfunction

  task press_step;
    begin
      KEY[1] = 1'b0; #250;
      KEY[1] = 1'b1; #250;
    end
  endtask

  task check_disp(input [2:0] sel, input [4:0] addr, input [31:0] exp, input [8*14-1:0] tag);
    begin
      SW[7:5] = sel; SW[4:0] = addr; #5;
      if (dut.value !== exp || HEX0 !== seg7(exp[3:0]) || HEX1 !== seg7(exp[7:4])) begin
        $display("ERROR %0s: value=%h exp=%h", tag, dut.value, exp);
        errors = errors + 1;
      end else
        $display("ok  %-14s = %h", tag, dut.value);
    end
  endtask

  initial begin
    // ---- Verify Part 2: lab_demos #(9) BNE path S0->S1->S12->S0 ----
    d_rst = 1; d_sw = 10'b0000_000101; #20; d_rst = 0; #5;
    if (d_hex[15:12] !== 4'd0) begin $display("ERROR lab9 rst state=%0d", d_hex[15:12]); errors = errors + 1; end
    d_step = 1; #20; d_step = 0; #20; // -> S1
    if (d_hex[15:12] !== 4'd1) begin $display("ERROR lab9 S1 state=%0d", d_hex[15:12]); errors = errors + 1; end
    d_step = 1; #20; d_step = 0; #20; // -> S12 (BNEEX)
    if (d_hex[15:12] !== 4'd12 || d_led[4] !== 1'b1 || d_hex[9] !== 1'b1) begin
      $display("ERROR lab9 BNE S12: state=%0d led=%b hex=%h", d_hex[15:12], d_led, d_hex);
      errors = errors + 1;
    end else $display("ok  lab_demos(9) BNE -> S12 (led[4]=1, hex[9]=1)");
    d_step = 1; #20; d_step = 0; #20; // -> S0
    if (d_hex[15:12] !== 4'd0) begin $display("ERROR lab9 return S0 state=%0d", d_hex[15:12]); errors = errors + 1; end

    // ---- Verify Part 3: Controller + ALU BNE edge cases ----
    e_rst = 1; @(posedge e_clk); #1; e_rst = 0; // release cleanly right after posedge in S0
    // Advance S0 -> S1 -> S12 (BNEEX)
    @(posedge e_clk); #1; // now in S1 (DECODE)
    @(posedge e_clk); #1; // now in S12 (BNEEX)
    if (u_ectl.md.state !== 4'd12) begin
      $display("ERROR BNE edge expected S12, got S%0d", u_ectl.md.state); errors = errors + 1;
    end
    e_a = 32'h0000_0000; e_b = 32'h0000_0000; #1; // $0 == $0 -> NOT taken
    if (e_pcen !== 1'b0 || e_zero !== 1'b1) begin
      $display("ERROR BNE $0==$0: pcen=%b zero=%b", e_pcen, e_zero); errors = errors + 1;
    end else $display("ok  BNE edge $0==$0 -> zero=1, pcen=0 (not taken)");
    // Signed overflow difference while still in S12: 0x80000000 != 0x7FFFFFFF
    e_a = 32'h8000_0000; e_b = 32'h7FFF_FFFF; #1;
    if (e_pcen !== 1'b1 || e_zero !== 1'b0) begin
      $display("ERROR BNE ovf diff: pcen=%b zero=%b res=%h", e_pcen, e_zero, e_res); errors = errors + 1;
    end else $display("ok  BNE edge 0x80000000!=0x7FFFFFFF (ovf) -> zero=0, pcen=1 (taken)");
    // Equal negative minint: 0x80000000 == 0x80000000 -> NOT taken
    e_a = 32'h8000_0000; e_b = 32'h8000_0000; #1;
    if (e_pcen !== 1'b0 || e_zero !== 1'b1) begin
      $display("ERROR BNE minint==minint: pcen=%b zero=%b", e_pcen, e_zero); errors = errors + 1;
    end else $display("ok  BNE edge 0x80000000==0x80000000 -> zero=1, pcen=0 (not taken)");

    // ---- Verify Part 1: top_de2_115 running prog/bne_fpga/memfile.dat ----
    KEY = 2'b10; SW = 18'b0; #300;
    KEY = 2'b11; #300;
    // Step 15 presses: 3 addi (12 cyc) + forward taken bne (3 cyc: S0->S1->S12->S0)
    for (i = 1; i <= 15; i = i + 1) begin
      press_step;
      if (i == 14 && LEDR[3:0] !== 4'd12) begin
        $display("ERROR STEP 14 expected S12 (BNEEX), got S%0d", LEDR[3:0]);
        errors = errors + 1;
      end
    end
    check_disp(3'b000, 5'd0, 32'h0000_0014, "BNE_STEP15 PC");
    check_disp(3'b001, 5'd0, 32'h1443_0001, "BNE_STEP15 IR");
    check_disp(3'b101, 5'd0, 32'd15,        "BNE_STEP15 cyc");

    // Switch to RUN mode and wait for done LED (LEDR[9] = 1 at Mem[84]=7, cycle 97)
    SW[9] = 1'b1;
    wait (LEDR[9] === 1'b1);
    #400;
    check_disp(3'b011, 5'd2,  32'd7,  "BNE_RUN R[2]");
    check_disp(3'b011, 5'd3,  32'd10, "BNE_RUN R[3]");
    check_disp(3'b011, 5'd4,  32'd1,  "BNE_RUN R[4]");
    check_disp(3'b011, 5'd5,  32'd11, "BNE_RUN R[5]");
    check_disp(3'b011, 5'd6,  32'd7,  "BNE_RUN R[6]");
    check_disp(3'b011, 5'd7,  32'd1,  "BNE_RUN R[7]");
    check_disp(3'b100, 5'd20, 32'd7,  "BNE_RUN M[80]");
    check_disp(3'b100, 5'd21, 32'd7,  "BNE_RUN M[84]");

    $display("bne_edge_and_fpga: done=%b, %0d errors -> %s", LEDR[9], errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
