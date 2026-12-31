
module full_adder_DF(
    input a, b, cin,
    output S, Cout
);

assign S = a ^ b ^ cin;
assign Cout = (a & b) | (b & cin) | (a & cin);

endmodule


module Lab1_Ex3(
    input [17:0] SW,
    output [7:0] LEDG,
    output [17:0] LEDR
);

assign LEDR = SW;
assign LEDG[7:2] = 6'b000000;

full_adder_DF DUT(
    .a(SW[1]),
    .b(SW[2]),
    .cin(SW[3]),
    .S(LEDG[0]),
    .Cout(LEDG[1])
);

endmodule