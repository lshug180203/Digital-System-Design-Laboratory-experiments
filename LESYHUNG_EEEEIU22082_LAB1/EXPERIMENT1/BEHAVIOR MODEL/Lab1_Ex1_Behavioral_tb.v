
`timescale 1ns/1ps

module Lab1_Ex1_Behavioral_tb;

reg a, b;

wire yand, yor, ynot;
wire ynand, ynor, yxor, yxnor;

allgate_BH DUT (
    .a(a),
    .b(b),
    .yand(yand),
    .yor(yor),
    .ynot(ynot),
    .ynand(ynand),
    .ynor(ynor),
    .yxor(yxor),
    .yxnor(yxnor)
);

initial begin

    $monitor("Time=%0t | A=%b B=%b | AND=%b OR=%b NOT=%b NAND=%b NOR=%b XOR=%b XNOR=%b",
             $time, a, b, yand, yor, ynot, ynand, ynor, yxor, yxnor);

    a = 0; b = 0;
    #10;

    a = 0; b = 1;
    #10;

    a = 1; b = 0;
    #10;

    a = 1; b = 1;
    #10;

    $finish;

end

endmodule
