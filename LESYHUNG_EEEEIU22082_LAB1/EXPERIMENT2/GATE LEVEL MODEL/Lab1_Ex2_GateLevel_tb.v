
`timescale 1ns/1ps

module Lab1_Ex2_GateLevel_tb;

reg a, b;
wire s, Cout;

half_adder_structural DUT(
    .a(a),
    .b(b),
    .s(s),
    .Cout(Cout)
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
