
module half_adder_structural(
    input a, b,
    output s, Cout
);

xor G1(s, a, b);
and G2(Cout, a, b);

endmodule


module Lab1_Ex2(
    input [17:0] SW,
    output [7:0] LEDG,
    output [17:0] LEDR
);

assign LEDR = SW;

half_adder_structural DUT(
    .a(SW[1]),
    .b(SW[2]),
    .s(LEDG[0]),
    .Cout(LEDG[1])
);

endmodule
