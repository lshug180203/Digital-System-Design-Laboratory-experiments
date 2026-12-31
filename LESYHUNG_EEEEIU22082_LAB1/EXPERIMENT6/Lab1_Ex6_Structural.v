
module Lab1_Ex6(
    input [17:0] SW,
    output [7:0] LEDG,
    output [17:0] LEDR
);

wire n_s0, n_s1;
wire a0, a1, a2, a3;

not g0(n_s0, SW[4]);
not g1(n_s1, SW[5]);

and g2(a0, SW[0], n_s0, n_s1);
and g3(a1, SW[1], n_s1, SW[4]);
and g4(a2, SW[2], SW[5], n_s0);
and g5(a3, SW[3], SW[5], SW[4]);

or g6(LEDG[0], a0, a1, a2, a3);

assign LEDR = SW;
assign LEDG[7:1] = 7'b0000000;

endmodule
