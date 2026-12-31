
module Lab1_Ex4(
    input [17:0] SW,
    output [7:0] LEDG,
    output [17:0] LEDR
);

wire [4:0] temp;

assign LEDR = SW;

assign temp = SW[3:0] + SW[7:4] + SW[8];

assign LEDG[3:0] = temp[3:0];
assign LEDG[4] = temp[4];
assign LEDG[7:5] = 3'b000;

endmodule
