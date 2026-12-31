`timescale 1ns/1ps
// tb_rom_scroller: Unit testbench verifying synchronous 32x7 msg_rom & 28-char scroller wrap
module tb_rom_scroller;
  reg         clk = 1'b0, rst_n = 1'b0, step = 1'b0;
  reg  [4:0]  rom_addr = 5'd0;
  wire [6:0]  rom_q;
  wire [55:0] disp;
  wire [4:0]  addr_o;
  integer     i, errors = 0;

  always #5 clk = ~clk;

  msg_rom  #(.STUDENT_ID(32'h00022082)) u_rom (.clk(clk), .addr(rom_addr), .q(rom_q));
  scroller #(.LEN(5'd28), .STUDENT_ID(32'h00022082)) u_scr (
    .clk(clk), .rst_n(rst_n), .step(step), .disp(disp), .addr_o(addr_o)
  );

  initial begin
    $dumpfile("rom_scroller.vcd");
    $dumpvars(0, tb_rom_scroller);

    // 1. Verify synchronous 1-clock read latency of msg_rom (addr=0 -> 'H' = 0001001 after posedge)
    rom_addr = 5'd0; @(posedge clk); #1;
    if (rom_q !== 7'b0001001) errors = errors + 1;
    // Changing rom_addr mid-cycle must NOT change rom_q until posedge clk!
    rom_addr = 5'd1; #2;
    if (rom_q !== 7'b0001001) begin
      $display("ERROR msg_rom is asynchronous instead of synchronous!");
      errors = errors + 1;
    end
    @(posedge clk); #1;
    if (rom_q !== 7'b0000110) errors = errors + 1; // 'E'

    // 2. Verify scroller shifts 28 characters ("HELLO dSd LAb3 - 00022082   ") and wraps addr 27 -> 0
    #5 rst_n = 1'b1;
    @(posedge clk); #1; // allow ROM to fetch addr 0 ('H')

    for (i = 0; i < 28; i = i + 1) begin
      step = 1'b1; @(posedge clk); #1;
      step = 1'b0; @(posedge clk); #1;
      if (i == 4) begin
        // After 5 steps, rightmost 5 chars (disp[34:0]) must be "HELLO"
        if (disp[34:0] !== {7'b0001001, 7'b0000110, 7'b1000111, 7'b1000111, 7'b1000000}) begin
          $display("ERROR HELLO window mismatch: %b", disp[34:0]);
          errors = errors + 1;
        end
      end
      if (i == 24) begin
        // After step 25 (addr 0..24 shifted in), disp holds all 8 Student ID digits "00022082"!
        if (disp !== {7'b1000000, 7'b1000000, 7'b1000000, 7'b0100100,
                      7'b0100100, 7'b1000000, 7'b0000000, 7'b0100100}) begin
          $display("ERROR Student ID 00022082 window mismatch: %h", disp);
          errors = errors + 1;
        end
      end
    end

    if (addr_o !== 5'd0) begin
      $display("ERROR scroller wrap at LEN=28 failed: addr_o=%0d", addr_o);
      errors = errors + 1;
    end

    $display("rom_scroller: sync 1-cycle ROM latency + Student ID 00022082 + 28-char wrap verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
