
module half_adder_behavior(
    input a, b,
    output reg sum, carry
);

always @(a, b) begin
    sum <= a ^ b;
    carry <= a & b;
end

endmodule


module Lab1_Ex2(
    input [17:0] SW,
    output [7:0] LEDG,
    output [17:0] LEDR
);

assign LEDR = SW;

half_adder_behavior DUT(
    .a(SW[1]),
    .b(SW[2]),
    .sum(LEDG[0]),
    .carry(LEDG[1])
);

endmodule
