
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


module Lab1_Ex3(
    input [17:0] SW,
    output [7:0] LEDG,
    output [17:0] LEDR
);

assign LEDR = SW;
assign LEDG[7:2] = 6'b000000;

full_adder_STRU DUT(
    .A(SW[1]),
    .B(SW[2]),
    .Cin(SW[3]),
    .Sum(LEDG[0]),
    .Carry(LEDG[1])
);

endmodule
