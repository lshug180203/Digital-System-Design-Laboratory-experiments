`timescale 1ns/1ps
// scroller: Address counter (0..LEN-1) + 56-bit 8-character shift register for Lab 3 Experiment 4
module scroller #(parameter [4:0]  LEN        = 5'd28,
                  parameter [31:0] STUDENT_ID = 32'h00022082)
                 (input         clk,
                  input         rst_n,
                  input         step,
                  output [55:0] disp,
                  output [4:0]  addr_o);
  reg  [4:0]  addr;
  reg  [55:0] sh;
  wire [6:0]  ch;

  msg_rom #(.STUDENT_ID(STUDENT_ID)) u_rom (.clk(clk), .addr(addr), .q(ch));

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      addr <= 5'd0;
      sh   <= {8{7'b1111111}};
    end else if (step) begin
      sh <= {sh[48:0], ch};
      if (addr == LEN - 5'd1) addr <= 5'd0;
      else                    addr <= addr + 5'd1;
    end
  end

  assign disp   = sh;
  assign addr_o = addr;
endmodule
