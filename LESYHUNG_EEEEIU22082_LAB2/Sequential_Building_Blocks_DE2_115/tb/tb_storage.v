`timescale 1ns/1ps
// tb_storage: Unit testbench comparing d_latch, dff_async, dff_sync, and reg_en #(8)
module tb_storage;
  reg        clk = 1'b0, rst_n = 1'b1, g = 1'b0, d = 1'b0, en = 1'b0;
  reg  [7:0] d8  = 8'h00;
  wire       q_latch, q_async, q_sync;
  wire [7:0] q_reg;
  integer    errors = 0;

  d_latch     u_lat   (.g(g),     .d(d),                  .q(q_latch));
  dff_async   u_async (.clk(clk), .rst_n(rst_n), .d(d),   .q(q_async));
  dff_sync    u_sync  (.clk(clk), .rst_n(rst_n), .d(d),   .q(q_sync));
  reg_en #(8) u_reg   (.clk(clk), .rst_n(rst_n), .en(en), .d(d8), .q(q_reg));

  task pulse_clk;
    begin
      #5 clk = 1'b1;
      #5 clk = 1'b0;
    end
  endtask

  initial begin
    $dumpfile("storage.vcd");
    $dumpvars(0, tb_storage);

    // 1. Async reset + sync reset via clock edge; prime latch
    g = 1'b1; d = 1'b0; rst_n = 1'b0;
    pulse_clk();
    g = 1'b0; rst_n = 1'b1; #4;
    if (q_latch !== 1'b0 || q_async !== 1'b0 || q_sync !== 1'b0 || q_reg !== 8'h00)
      errors = errors + 1;

    // 2. Latch transparency while g=1 vs flip-flop hold without clock edge
    g = 1'b1; #3 d = 1'b1; #3;
    if (q_latch !== 1'b1 || q_async !== 1'b0 || q_sync !== 1'b0) begin
      $display("ERROR transparency: lat=%b async=%b sync=%b", q_latch, q_async, q_sync);
      errors = errors + 1;
    end
    #3 d = 1'b0; #3 d = 1'b1; #3;
    // Close latch gate -> hold 1 even when d drops to 0
    g = 1'b0; #3 d = 1'b0; #4;
    if (q_latch !== 1'b1) begin
      $display("ERROR latch hold: q_latch=%b", q_latch);
      errors = errors + 1;
    end

    // 3. Rising clock edge samples d=1 and loads reg_en=0xA5
    d = 1'b1; en = 1'b1; d8 = 8'hA5; #2;
    pulse_clk();
    if (q_async !== 1'b1 || q_sync !== 1'b1 || q_reg !== 8'hA5) begin
      $display("ERROR clocked load: async=%b sync=%b reg=%h", q_async, q_sync, q_reg);
      errors = errors + 1;
    end

    // 4. Async reset clears dff_async and reg_en immediately, while dff_sync waits for posedge clk!
    d = 1'b0; #3 rst_n = 1'b0; #4;
    if (q_async !== 1'b0 || q_reg !== 8'h00 || q_sync !== 1'b1) begin
      $display("ERROR async vs sync reset mid-cycle: async=%b sync=%b reg=%h", q_async, q_sync, q_reg);
      errors = errors + 1;
    end
    pulse_clk();
    if (q_sync !== 1'b0) begin
      $display("ERROR sync reset at clock edge: q_sync=%b", q_sync);
      errors = errors + 1;
    end

    // 5. Register load enable hold (en=0) vs load (en=1)
    rst_n = 1'b1; en = 1'b0; d8 = 8'h3C; #2;
    pulse_clk();
    if (q_reg !== 8'h00) errors = errors + 1;
    en = 1'b1; #2;
    pulse_clk();
    if (q_reg !== 8'h3C) errors = errors + 1;

    #5;
    $display("storage: d_latch, dff_async, dff_sync, reg_en verified, %0d errors -> %s",
             errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
