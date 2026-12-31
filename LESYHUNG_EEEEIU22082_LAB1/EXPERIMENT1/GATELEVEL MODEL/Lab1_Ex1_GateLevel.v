
module allgate_GL (
    input a, b,
    output yand, yor, ynot,
    output ynand, ynor, yxor, yxnor
);

and  G1 (yand, a, b);
or   G2 (yor, a, b);
not  G3 (ynot, a);
nand G4 (ynand, a, b);
nor  G5 (ynor, a, b);
xor  G6 (yxor, a, b);
xnor G7 (yxnor, a, b);

endmodule


module Lab1_Ex1 (
    input [17:0] SW,
    output [7:0] LEDG,
    output [17:0] LEDR
);

assign LEDR = SW;

allgate_GL DUT (
    .a(SW[1]),
    .b(SW[2]),
    .yand(LEDG[0]),
    .yor(LEDG[1]),
    .ynot(LEDG[2]),
    .ynand(LEDG[3]),
    .ynor(LEDG[4]),
    .yxor(LEDG[5]),
    .yxnor(LEDG[6])
);

endmodule
