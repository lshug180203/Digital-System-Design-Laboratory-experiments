// tb_extra_boards: Supplementary verification for board top levels omitted from tb_boards.v
//   Covers: lab4_e2_top (6 manual cases x 2 halves), lab4_e4_top (10 manual addresses),
//           lab4_e6_top (6 manual immediates x 2 mux modes), lab4_e8_top (11 manual ALU ops x 2 views),
//           dmem debug read port (a2/rd2), lab4_e1_top held-KEY0 single-load protection,
//           and lab4_e10_top simultaneous KEY0+KEY2 load priority.
`timescale 1ns/1ps
module tb_extra_boards;
  reg         clk = 1'b0;
  reg  [3:0]  KEY = 4'b1111;
  reg  [17:0] SW  = 18'b0;

  wire [17:0] LEDR1, LEDR2, LEDR4, LEDR6, LEDR8, LEDR10;
  wire [8:0]  LEDG1, LEDG2, LEDG4, LEDG6, LEDG8, LEDG10;
  wire [6:0]  E1_H0, E1_H1, E1_H2, E1_H3, E1_H4, E1_H5, E1_H6, E1_H7;
  wire [6:0]  E2_H0, E2_H1, E2_H2, E2_H3, E2_H4, E2_H5, E2_H6, E2_H7;
  wire [6:0]  E4_H0, E4_H1, E4_H2, E4_H3, E4_H4, E4_H5, E4_H6, E4_H7;
  wire [6:0]  E6_H0, E6_H1, E6_H2, E6_H3, E6_H4, E6_H5, E6_H6, E6_H7;
  wire [6:0]  E8_H0, E8_H1, E8_H2, E8_H3, E8_H4, E8_H5, E8_H6, E8_H7;
  wire [6:0]  E10_H0, E10_H1, E10_H2, E10_H3, E10_H4, E10_H5, E10_H6, E10_H7;

  // Standalone dmem instance for a2/rd2 debug read-port verification
  reg         dm_we = 1'b0;
  reg  [31:0] dm_a  = 32'b0;
  reg  [31:0] dm_wd = 32'b0;
  reg  [5:0]  dm_a2 = 6'b0;
  wire [31:0] dm_rd, dm_rd2;

  integer errors = 0;

  always #10 clk = ~clk;

  lab4_e1_top e1 (.CLOCK_50(clk), .KEY(KEY), .SW(SW), .LEDR(LEDR1), .LEDG(LEDG1),
                  .HEX0(E1_H0), .HEX1(E1_H1), .HEX2(E1_H2), .HEX3(E1_H3),
                  .HEX4(E1_H4), .HEX5(E1_H5), .HEX6(E1_H6), .HEX7(E1_H7));

  lab4_e2_top e2 (.CLOCK_50(clk), .KEY(KEY), .SW(SW), .LEDR(LEDR2), .LEDG(LEDG2),
                  .HEX0(E2_H0), .HEX1(E2_H1), .HEX2(E2_H2), .HEX3(E2_H3),
                  .HEX4(E2_H4), .HEX5(E2_H5), .HEX6(E2_H6), .HEX7(E2_H7));

  lab4_e4_top e4 (.CLOCK_50(clk), .KEY(KEY), .SW(SW), .LEDR(LEDR4), .LEDG(LEDG4),
                  .HEX0(E4_H0), .HEX1(E4_H1), .HEX2(E4_H2), .HEX3(E4_H3),
                  .HEX4(E4_H4), .HEX5(E4_H5), .HEX6(E4_H6), .HEX7(E4_H7));

  lab4_e6_top e6 (.CLOCK_50(clk), .KEY(KEY), .SW(SW), .LEDR(LEDR6), .LEDG(LEDG6),
                  .HEX0(E6_H0), .HEX1(E6_H1), .HEX2(E6_H2), .HEX3(E6_H3),
                  .HEX4(E6_H4), .HEX5(E6_H5), .HEX6(E6_H6), .HEX7(E6_H7));

  lab4_e8_top e8 (.CLOCK_50(clk), .KEY(KEY), .SW(SW), .LEDR(LEDR8), .LEDG(LEDG8),
                  .HEX0(E8_H0), .HEX1(E8_H1), .HEX2(E8_H2), .HEX3(E8_H3),
                  .HEX4(E8_H4), .HEX5(E8_H5), .HEX6(E8_H6), .HEX7(E8_H7));

  lab4_e10_top e10 (.CLOCK_50(clk), .KEY(KEY), .SW(SW), .LEDR(LEDR10), .LEDG(LEDG10),
                    .HEX0(E10_H0), .HEX1(E10_H1), .HEX2(E10_H2), .HEX3(E10_H3),
                    .HEX4(E10_H4), .HEX5(E10_H5), .HEX6(E10_H6), .HEX7(E10_H7));

  dmem dm_dbg (.clk(clk), .we(dm_we), .a(dm_a), .wd(dm_wd), .rd(dm_rd),
               .a2(dm_a2), .rd2(dm_rd2));

  // Decode active-low 7-segment code back to 4-bit hex digit
  function [3:0] seg2hex;
    input [6:0] s;
    begin
      case (s)
        7'b1000000: seg2hex = 4'h0; 7'b1111001: seg2hex = 4'h1;
        7'b0100100: seg2hex = 4'h2; 7'b0110000: seg2hex = 4'h3;
        7'b0011001: seg2hex = 4'h4; 7'b0010010: seg2hex = 4'h5;
        7'b0000010: seg2hex = 4'h6; 7'b1111000: seg2hex = 4'h7;
        7'b0000000: seg2hex = 4'h8; 7'b0010000: seg2hex = 4'h9;
        7'b0001000: seg2hex = 4'hA; 7'b0000011: seg2hex = 4'hB;
        7'b1000110: seg2hex = 4'hC; 7'b0100001: seg2hex = 4'hD;
        7'b0000110: seg2hex = 4'hE; 7'b0001110: seg2hex = 4'hF;
        default:    seg2hex = 4'hX;
      endcase
    end
  endfunction

  function [31:0] decode8;
    input [6:0] h7, h6, h5, h4, h3, h2, h1, h0;
    begin
      decode8 = {seg2hex(h7), seg2hex(h6), seg2hex(h5), seg2hex(h4),
                 seg2hex(h3), seg2hex(h2), seg2hex(h1), seg2hex(h0)};
    end
  endfunction

  task check32;
    input [8*32-1:0] label;
    input [31:0]     got;
    input [31:0]     exp;
    begin
      if (got !== exp) begin
        $display("ERROR %0s: got=%h expected=%h", label, got, exp);
        errors = errors + 1;
      end
    end
  endtask

  task check1;
    input [8*32-1:0] label;
    input            got;
    input            exp;
    begin
      if (got !== exp) begin
        $display("ERROR %0s: got=%b expected=%b", label, got, exp);
        errors = errors + 1;
      end
    end
  endtask

  // ---- E2 helper: signed 8-bit a (SW15-8), b (SW7-0), both halves
  task check_e2;
    input [7:0]  a8, b8;
    input [15:0] exp_lo, exp_hi;
    begin
      SW = {1'b0, 1'b0, a8, b8}; #1;
      check32("E2 HEX lo", decode8(E2_H7,E2_H6,E2_H5,E2_H4,E2_H3,E2_H2,E2_H1,E2_H0),
              {a8, b8, exp_lo});
      SW = {1'b1, 1'b0, a8, b8}; #1;
      check32("E2 HEX hi", decode8(E2_H7,E2_H6,E2_H5,E2_H4,E2_H3,E2_H2,E2_H1,E2_H0),
              {a8, b8, exp_hi});
    end
  endtask

  // ---- E4 helper: word address SW[5:0] -> expected 32-bit instruction
  task check_e4;
    input [5:0]  word_addr;
    input [31:0] exp_instr;
    begin
      SW = {12'b0, word_addr}; #1;
      check32("E4 imem HEX", decode8(E4_H7,E4_H6,E4_H5,E4_H4,E4_H3,E4_H2,E4_H1,E4_H0),
              exp_instr);
    end
  endtask

  // ---- E6 helper: 16-bit immediate -> SignImm (SW17=0) and SignImm<<2 (SW17=1)
  task check_e6;
    input [15:0] imm16;
    input [31:0] exp_se, exp_sh;
    begin
      SW = {1'b0, 1'b0, imm16}; #1;
      check32("E6 signext HEX", decode8(E6_H7,E6_H6,E6_H5,E6_H4,E6_H3,E6_H2,E6_H1,E6_H0),
              exp_se);
      SW = {1'b1, 1'b0, imm16}; #1;
      check32("E6 sl2 HEX", decode8(E6_H7,E6_H6,E6_H5,E6_H4,E6_H3,E6_H2,E6_H1,E6_H0),
              exp_sh);
    end
  endtask

  // ---- E8 helper: ALUControl SW[17:15], a=SW[13:7], b=SW[6:0]
  task check_e8;
    input [2:0]  ctl;
    input [6:0]  a7, b7;
    input [31:0] exp_res;
    input        exp_z;
    reg   [15:0] a16, b16;
    begin
      a16 = {{9{a7[6]}}, a7};
      b16 = {{9{b7[6]}}, b7};
      SW = {ctl, 1'b0, a7, b7}; #1;
      check32("E8 result HEX", decode8(E8_H7,E8_H6,E8_H5,E8_H4,E8_H3,E8_H2,E8_H1,E8_H0),
              exp_res);
      check1 ("E8 zero LEDG0", LEDG8[0], exp_z);
      SW = {ctl, 1'b1, a7, b7}; #1;
      check32("E8 operands HEX", decode8(E8_H7,E8_H6,E8_H5,E8_H4,E8_H3,E8_H2,E8_H1,E8_H0),
              {a16, b16});
    end
  endtask

  initial begin
    // === 1. Experiment 2 (lab4_e2_top) — all 6 manual Table 5 cases ===
    check_e2(8'h05, 8'h07, 16'h000C, 16'h0000); //   5 +   7 =   12
    check_e2(8'h7F, 8'h01, 16'h0080, 16'h0000); // 127 +   1 =  128
    check_e2(8'hFF, 8'h01, 16'h0000, 16'h0000); //  -1 +   1 =    0
    check_e2(8'h80, 8'hFF, 16'hFF7F, 16'hFFFF); //-128 + (-1)= -129
    check_e2(8'h64, 8'h64, 16'h00C8, 16'h0000); // 100 + 100 =  200
    check_e2(8'hCE, 8'h14, 16'hFFE2, 16'hFFFF); // -50 +  20 =  -30

    // === 2. Experiment 4 (lab4_e4_top) — all 10 manual Table 9 addresses ===
    check_e4(6'd0,  32'h20080020);
    check_e4(6'd1,  32'h20090037);
    check_e4(6'd2,  32'h01098024);
    check_e4(6'd4,  32'hAC100004);
    check_e4(6'd8,  32'h12320009);
    check_e4(6'd10, 32'h32320048);
    check_e4(6'd14, 32'h0251A02A);
    check_e4(6'd17, 32'h0800000E);
    check_e4(6'd31, 32'h0800001F);
    check_e4(6'd40, 32'h00000000);

    // === 3. Experiment 6 (lab4_e6_top) — all 6 manual Table 13 immediates ===
    check_e6(16'h0005, 32'h00000005, 32'h00000014);
    check_e6(16'h0044, 32'h00000044, 32'h00000110);
    check_e6(16'h7FFF, 32'h00007FFF, 32'h0001FFFC);
    check_e6(16'h8000, 32'hFFFF8000, 32'hFFFE0000);
    check_e6(16'hFFF7, 32'hFFFFFFF7, 32'hFFFFFFDC);
    check_e6(16'h0009, 32'h00000009, 32'h00000024);

    // === 4. Experiment 8 (lab4_e8_top) — all 11 manual Table 16 ALU ops ===
    check_e8(3'b010, 7'd8,   7'd2,   32'h0000000A, 1'b0); // ADD  8,  2 -> 10
    check_e8(3'b110, 7'd8,   7'd2,   32'h00000006, 1'b0); // SUB  8,  2 -> 6
    check_e8(3'b000, 7'd8,   7'd2,   32'h00000000, 1'b1); // AND  8,  2 -> 0 (zero=1)
    check_e8(3'b001, 7'd8,   7'd2,   32'h0000000A, 1'b0); // OR   8,  2 -> 10
    check_e8(3'b111, 7'd8,   7'd2,   32'h00000000, 1'b1); // SLT  8,  2 -> 0 (zero=1)
    check_e8(3'b111, 7'd2,   7'd8,   32'h00000001, 1'b0); // SLT  2,  8 -> 1
    check_e8(3'b110, 7'd8,   7'd8,   32'h00000000, 1'b1); // SUB  8,  8 -> 0 (zero=1)
    check_e8(3'b111, -7'd5,  7'd3,   32'h00000001, 1'b0); // SLT -5,  3 -> 1
    check_e8(3'b111, 7'd3,  -7'd5,   32'h00000000, 1'b1); // SLT  3, -5 -> 0 (zero=1)
    check_e8(3'b010, 7'd63,  7'd63,  32'h0000007E, 1'b0); // ADD 63, 63 -> 126
    check_e8(3'b110, -7'd64, 7'd63,  32'hFFFFFF81, 1'b0); // SUB -64,63 -> -127

    // === 5. Experiment 9 (dmem) — secondary debug read port a2/rd2 ===
    dm_a = 32'd4; dm_a2 = 6'd1; #1;
    check32("dmem rd2 init", dm_rd2, 32'h00000000);
    dm_we = 1'b1; dm_a = 32'd4;   dm_wd = 32'h11223344; @(posedge clk); #1;
    dm_we = 1'b1; dm_a = 32'd8;   dm_wd = 32'h55667788; @(posedge clk); #1;
    dm_we = 1'b1; dm_a = 32'd252; dm_wd = 32'hCAFEBABE; @(posedge clk); #1;
    dm_we = 1'b0; dm_a = 32'd4;   dm_wd = 32'hFFFFFFFF; @(posedge clk); #1; // write-protect check
    dm_a = 32'd8; dm_a2 = 6'd1;  #1;
    check32("dmem rd2 word 1",  dm_rd2, 32'h11223344);
    check32("dmem rd  word 2",  dm_rd,  32'h55667788);
    dm_a2 = 6'd63; #1;
    check32("dmem rd2 word 63", dm_rd2, 32'hCAFEBABE);

    // === 6. Experiment 1 (lab4_e1_top) — held KEY0 must load ONLY ONCE ===
    KEY = 4'b1101; repeat (3) @(posedge clk); #1; // KEY1 reset
    KEY = 4'b1111; repeat (3) @(posedge clk); #1;
    SW  = 18'h00400;
    KEY[0] = 1'b0; repeat (4) @(posedge clk); #1; // press & hold KEY0
    check32("E1 loaded once", decode8(E1_H7,E1_H6,E1_H5,E1_H4,E1_H3,E1_H2,E1_H1,E1_H0),
            32'h00000400);
    check1 ("E1 LEDG0 held", LEDG1[0], 1'b1);
    SW  = 18'h3FFFF;                              // change SW while KEY0 is STILL held
    repeat (6) @(posedge clk); #1;
    check32("E1 holds while KEY0 held", decode8(E1_H7,E1_H6,E1_H5,E1_H4,E1_H3,E1_H2,E1_H1,E1_H0),
            32'h00000400);
    KEY[0] = 1'b1; repeat (4) @(posedge clk); #1; // release KEY0
    check1 ("E1 LEDG0 released", LEDG1[0], 1'b0);

    // === 7. Experiment 10 (lab4_e10_top) — simultaneous KEY0 + KEY2 gives load priority ===
    // Load R[5] = 0x055 while pressing both KEY0 (exec) and KEY2 (load) on the same clock
    SW = {3'b010, 5'd5, 5'd1, 5'd2}; // rd=5, SW[9:0] = {5'd1, 5'd2} = 10'h022
    KEY[0] = 1'b0; KEY[2] = 1'b0;
    repeat (5) @(posedge clk); #1;
    KEY[0] = 1'b1; KEY[2] = 1'b1;
    repeat (4) @(posedge clk); #1;
    check32("E10 load priority rdval", {16'b0, e10.rdval[15:0]}, 32'h00000022);

    $display("extra_boards: %0d errors -> %s", errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
