`timescale 1ns/1ps
// ram16x8: 16 x 8-bit single-port synchronous write & synchronous read-first RAM (M9K template)
//   During simultaneous read/write to addr, dout outputs the OLD content of mem[addr]
module ram16x8 (input            clk,
                input            we,
                input      [3:0] addr,
                input      [7:0] din,
                output reg [7:0] dout);
  (* ramstyle = "M9K" *) reg [7:0] mem [0:15];

  always @(posedge clk) begin
    if (we) mem[addr] <= din;
    dout <= mem[addr];
  end
endmodule
