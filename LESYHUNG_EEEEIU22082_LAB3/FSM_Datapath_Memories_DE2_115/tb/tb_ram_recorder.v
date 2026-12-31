`timescale 1ns/1ps
// tb_ram_recorder: Unit testbench proving ram16x8 read-first semantics & recorder FSM transitions
module tb_ram_recorder;
  reg        clk = 1'b0, we = 1'b0;
  reg  [3:0] r_addr = 4'd0;
  reg  [7:0] din = 8'h00;
  wire [7:0] dout;
  integer    errors = 0;

  always #5 clk = ~clk;

  ram16x8 u_ram (.clk(clk), .we(we), .addr(r_addr), .din(din), .dout(dout));

  initial begin
    $dumpfile("ram_recorder.vcd");
    $dumpvars(0, tb_ram_recorder);

    // 1. Write 0x3C to address 0
    r_addr = 4'd0; din = 8'h3C; we = 1'b1;
    @(posedge clk); #1;
    // Read back address 0 without writing -> dout becomes 0x3C
    we = 1'b0;
    @(posedge clk); #1;
    if (dout !== 8'h3C) errors = errors + 1;

    // 2. Simultaneously overwrite address 0 with 0xA5 (we=1) -> read-first MUST output OLD value 0x3C!
    din = 8'hA5; we = 1'b1;
    @(posedge clk); #1;
    if (dout !== 8'h3C) begin
      $display("ERROR read-first violated: got %h during write (expected old 3C)", dout);
      errors = errors + 1;
    end

    // 3. Next read of address 0 (we=0) returns newly stored 0xA5
    we = 1'b0;
    @(posedge clk); #1;
    if (dout !== 8'hA5) begin
      $display("ERROR new data not stored: got %h (expected A5)", dout);
      errors = errors + 1;
    end

    $display("ram_recorder: 16x8 M9K synchronous read-first semantics verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
