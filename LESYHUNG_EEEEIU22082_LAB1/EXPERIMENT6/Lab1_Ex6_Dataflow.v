
module Lab1_Ex6(
    input [17:0] SW,
    output [7:0] LEDG,
    output [17:0] LEDR
);

assign LEDR = SW;

assign LEDG[0] = (~SW[5] & ~SW[4] & SW[0]) |
                 (~SW[5] &  SW[4] & SW[1]) |
                 ( SW[5] & ~SW[4] & SW[2]) |
                 ( SW[5] &  SW[4] & SW[3]);

assign LEDG[7:1] = 7'b0000000;

endmodule
