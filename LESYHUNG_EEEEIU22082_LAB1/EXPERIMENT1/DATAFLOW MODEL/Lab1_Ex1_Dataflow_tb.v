
`timescale 1ns/1ps

module Lab1_Ex1_Dataflow_tb;

reg a, b;
wire yand, yor, ynot, ynand, ynor, yxor, yxnor;

allgate_DF DUT (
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
