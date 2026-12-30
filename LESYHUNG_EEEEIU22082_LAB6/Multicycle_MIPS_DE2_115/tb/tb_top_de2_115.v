// tb_top_de2_115: LAB 11 - full DE2-115 top-level testbench (active-low KEY[1:0],
//   all 8 display modes on SW[7:5], HEX7..HEX0 active-low decoding, LEDR indicators)
module tb_top_de2_115;
  reg         CLOCK_50 = 0;
  reg  [1:0]  KEY = 2'b10;     // active-low: KEY[0]=0 (reset pressed), KEY[1]=1 (released)
  reg  [17:0] SW  = 18'b0;
  wire [17:0] LEDR;
  wire [6:0]  HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7;
  integer     errors = 0, i;

  // Instantiate cpu_board via top_de2_115 hierarchy? top_de2_115 fixes DIV=23, DB=19,
  // so use defparam or test via small-parameter wrapper equivalent; here we override
  // via defparam so top_de2_115 itself is directly under test in fast simulation!
  top_de2_115 dut (CLOCK_50, KEY, SW, LEDR, HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7);
  defparam dut.board.DIV = 2;
  defparam dut.board.DB  = 2;

  always #10 CLOCK_50 = ~CLOCK_50; // 50 MHz (20 ns period)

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
      KEY[1] = 1'b0; #250;     // active-low press
      KEY[1] = 1'b1; #250;     // release
    end
  endtask

  task check_display(input [2:0] sel, input [4:0] addr, input [31:0] exp, input [8*14-1:0] label);
    begin
      SW[7:5] = sel; SW[4:0] = addr; #5;
      if (dut.value !== exp ||
          HEX0 !== seg7(exp[3:0])   || HEX1 !== seg7(exp[7:4])   ||
          HEX2 !== seg7(exp[11:8])  || HEX3 !== seg7(exp[15:12]) ||
          HEX4 !== seg7(exp[19:16]) || HEX5 !== seg7(exp[23:20]) ||
          HEX6 !== seg7(exp[27:24]) || HEX7 !== seg7(exp[31:28])) begin
        $display("ERROR %s: value=%h (exp %h) HEX0=%b", label, dut.value, exp, HEX0);
        errors = errors + 1;
      end else
        $display("ok  %-14s sel=%b addr=%2d -> %h (HEX7..0 verified)", label, sel, addr, dut.value);
    end
  endtask

  initial begin
    $dumpfile("top_de2_115.vcd");
    $dumpvars(0, tb_top_de2_115);

    // Test A: Reset via active-low KEY[0] = 0
    KEY = 2'b10; SW = 18'b0; #300;
    KEY = 2'b11; #300; // release reset
    if (LEDR[3:0] !== 4'd0 || LEDR[9] !== 1'b0) begin
      $display("ERROR after reset: state=S%0d done=%b", LEDR[3:0], LEDR[9]);
      errors = errors + 1;
    end else $display("ok  Reset: state=S0, done=0, cycles=0");

    // Test B: STEP mode - first 16 presses (4 instructions: 3 addi + 1 or)
    for (i = 1; i <= 16; i = i + 1) begin
      press_step;
      SW[7:5] = 3'b000; #5;
      $display("  STEP %2d: state=S%-2d PC=%h IR=%h", i, LEDR[3:0], dut.board.pc, dut.board.instr);
    end
    check_display(3'b000, 5'd0,  32'h00000010, "STEP16 PC");
    check_display(3'b001, 5'd0,  32'h00e22025, "STEP16 IR");
    check_display(3'b011, 5'd2,  32'h00000005, "STEP16 R[2]");
    check_display(3'b011, 5'd3,  32'h0000000c, "STEP16 R[3]");
    check_display(3'b011, 5'd7,  32'h00000003, "STEP16 R[7]");
    check_display(3'b011, 5'd4,  32'h00000007, "STEP16 R[4]");
    check_display(3'b101, 5'd0,  32'h00000010, "STEP16 cycles");

    // Test C & D: RUN mode until done LED (LEDR[9]) turns on
    SW[9] = 1'b1;
    wait (LEDR[9] === 1'b1);
    // Let halt loop run a couple cycles and inspect all 8 display modes
    #400;
    check_display(3'b011, 5'd2,  32'h00000007, "RUN R[2]");
    check_display(3'b011, 5'd7,  32'h00000007, "RUN R[7]");
    check_display(3'b011, 5'd5,  32'h0000000b, "RUN R[5]");
    check_display(3'b100, 5'd20, 32'h00000007, "RUN Mem[80]");
    check_display(3'b100, 5'd21, 32'h00000007, "RUN Mem[84]");
    // Verify sel=010 (ALUOut), sel=110 (Adr), sel=111 (WriteData) match internal wires
    check_display(3'b010, 5'd0,  dut.board.aluout,    "RUN ALUOut");
    check_display(3'b110, 5'd0,  dut.board.adr,       "RUN Adr");
    check_display(3'b111, 5'd0,  dut.board.writedata, "RUN WriteData");

    $display("top_de2_115: done=%b, %0d errors -> %s", LEDR[9], errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
