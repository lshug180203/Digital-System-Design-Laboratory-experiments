
`timescale 1ns/1ps

module Lab1_Ex4_Structural_tb;

reg [3:0] A, B;
reg Cin;

wire [3:0] Sum;
wire Cout;

integer i, j, k;
integer errors;

Lab1_Ex4 DUT(
    .A(A),
    .B(B),
    .Cin(Cin),
    .Sum(Sum),
    .Cout(Cout)
);

initial begin
    errors = 0;

    for (i = 0; i < 16; i = i + 1) begin
        for (j = 0; j < 16; j = j + 1) begin
            for (k = 0; k < 2; k = k + 1) begin
                A = i;
                B = j;
                Cin = k;

                #10;

                if ({Cout, Sum} !== (A + B + Cin)) begin
                    errors = errors + 1;
                    $display("ERROR: A=%b B=%b Cin=%b Sum=%b Cout=%b",
                             A, B, Cin, Sum, Cout);
                end
            end
        end
    end

    if (errors == 0)
        $display("STRUCTURAL: ALL 512 TESTS PASSED");
    else
        $display("STRUCTURAL: %d TESTS FAILED", errors);

    $finish;
end

endmodule
