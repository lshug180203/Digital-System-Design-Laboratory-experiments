
module allgate_DF (
    input a, b,
    output yand, yor, ynot,
    output ynand, ynor, yxor, yxnor
);

assign yand  = a & b;
assign yor   = a | b;
assign ynot  = ~a;
assign ynand = ~(a & b);
assign ynor  = ~(a | b);
assign yxor  = a ^ b;
assign yxnor = ~(a ^ b);

endmodule


module Lab1_Ex1 (
    input [17:0] SW,
    output [7:0] LEDG,
    output [17:0] LEDR
);

assign LEDR = SW;

allgate_DF DUT (
    SW[1],
    SW[2],
    LEDG[0],
    LEDG[1],
    LEDG[2],
    LEDG[3],
    LEDG[4],
    LEDG[5],
    LEDG[6]
);

endmodule
