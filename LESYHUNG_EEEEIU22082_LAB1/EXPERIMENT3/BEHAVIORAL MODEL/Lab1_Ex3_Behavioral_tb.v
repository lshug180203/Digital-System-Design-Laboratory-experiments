`timescale 1ns/1ps


module Lab1_Ex3_Behavioral_tb;

reg A, B, Cin;
wire S, Cout;

full_adder_BH DUT(
.A(A),
.B(B),
.Cin(Cin),
.S(S),
.Cout(Cout)
);

initial begin
A = 0; B = 0; Cin = 0;
#10;

A = 0; B = 0; Cin = 1;
#10;

A = 0; B = 1; Cin = 0;
#10;

A = 0; B = 1; Cin = 1;
#10;

A = 1; B = 0; Cin = 0;
#10;

A = 1; B = 0; Cin = 1;
#10;

A = 1; B = 1; Cin = 0;
#10;

A = 1; B = 1; Cin = 1;
#10;

$finish;
end

endmodule