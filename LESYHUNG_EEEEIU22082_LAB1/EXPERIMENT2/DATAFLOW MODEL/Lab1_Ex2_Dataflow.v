
module half_adder_dataflow(
    input a, b,
    output s, Cout
);

assign s = a ^ b;
assign Cout = a & b;

endmodule


module Lab1_Ex2(
    input [17:0] SW,
    output [7:0] LEDG,
    output [17:0] LEDR
);

assign LEDR = SW;

half_adder_dataflow DUT(
    .a(SW[1]),
    .b(SW[2]),
    .s(LEDG[0]),
    .Cout(LEDG[1])
);

endmodule
