
module full_adder_BH(
    input A, B, Cin,
    output reg S, Cout
);

always @(A or B or Cin) begin
    S = A ^ B ^ Cin;
    Cout = (A & B) | (B & Cin) | (A & Cin);
end

endmodule


module Lab1_Ex3(
    input [17:0] SW,
    output [7:0] LEDG,
    output [17:0] LEDR
);

assign LEDR = SW;
assign LEDG[7:2] = 6'b000000;

full_adder_BH DUT(
    .A(SW[1]),
    .B(SW[2]),
    .Cin(SW[3]),
    .S(LEDG[0]),
    .Cout(LEDG[1])
);

endmodule
