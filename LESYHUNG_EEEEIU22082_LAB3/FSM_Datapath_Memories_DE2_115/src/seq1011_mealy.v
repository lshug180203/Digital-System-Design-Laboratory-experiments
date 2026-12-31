`timescale 1ns/1ps
// seq1011_mealy: 4-state overlapping "1011" Mealy sequence detector (3-block FSM template)
//   S0 = idle, S1 = "1", S2 = "10", S3 = "101"; z = (st == S3) && x asserts before enabling edge
module seq1011_mealy (input        clk,
                      input        rst_n,
                      input        en,
                      input        x,
                      output       z,
                      output [1:0] state);
  localparam [1:0] S0 = 2'd0, S1 = 2'd1, S2 = 2'd2, S3 = 2'd3;
  reg [1:0] st, nx;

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
      S3:      nx = x ? S1 : S2;
      default: nx = S0;
    endcase
  end

  // (3) Mealy output logic (depends on both state st and current input x)
  assign z     = (st == S3) && x;
  assign state = st;
endmodule
