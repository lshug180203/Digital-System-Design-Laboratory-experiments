
module full_adder_STRU(
    input A, B, Cin,
    output Sum, Carry
);

wire x, y, z;

xor G1(x, A, B);
xor G2(Sum, x, Cin);
and G3(y, x, Cin);
and G4(z, A, B);
or G5(Carry, z, y);

endmodule


module four_bit_adder_STRU(
    input cin,
    input [3:0] a, b,
    output [3:0] s,
    output cout
);

wire [2:0] C;

full_adder_STRU FA0(a[0], b[0], cin, s[0], C[0]);
full_adder_STRU FA1(a[1], b[1], C[0], s[1], C[1]);
full_adder_STRU FA2(a[2], b[2], C[1], s[2], C[2]);
full_adder_STRU FA3(a[3], b[3], C[2], s[3], cout);

endmodule


module Lab1_Ex4(
    input [3:0] A, B,
    input Cin,
    output [3:0] Sum,
    output Cout
);

four_bit_adder_STRU DUT(
    .a(A),
    .b(B),
    .cin(Cin),
    .s(Sum),
    .cout(Cout)
);

endmodule
