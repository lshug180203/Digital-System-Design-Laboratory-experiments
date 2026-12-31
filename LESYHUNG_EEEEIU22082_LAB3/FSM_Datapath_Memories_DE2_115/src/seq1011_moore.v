`timescale 1ns/1ps
// seq1011_moore: 5-state overlapping "1011" Moore sequence detector (3-block FSM template)
//   S0 = idle, S1 = "1", S2 = "10", S3 = "101", S4 = "1011" (z = 1)
module seq1011_moore (input        clk,
                      input        rst_n,
                      input        en,
                      input        x,
                      output       z,
                      output [2:0] state);
  localparam [2:0] S0 = 3'd0, S1 = 3'd1, S2 = 3'd2, S3 = 3'd3, S4 = 3'd4;
  reg [2:0] st, nx;

  // (1) State register
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n)  st <= S0;
    else if (en) st <= nx;
  end

  // (2) Next-state combinational logic
  always @(*) begin
    nx = st;
    case (st)
      S0:      nx = x ? S1 : S0;
      S1:      nx = x ? S1 : S2;
      S2:      nx = x ? S3 : S0;
      S3:      nx = x ? S4 : S2;
      S4:      nx = x ? S1 : S2; // overlapping: trailing '1' starts next "1011", '0' forms "10"
      default: nx = S0;
    endcase
  end

  // (3) Moore output logic (depends solely on state st)
  assign z     = (st == S4);
  assign state = st;
endmodule
