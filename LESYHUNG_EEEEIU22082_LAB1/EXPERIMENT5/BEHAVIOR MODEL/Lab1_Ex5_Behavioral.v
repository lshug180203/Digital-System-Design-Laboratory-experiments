
module Lab1_Ex5(
    input [17:0] SW,
    output [7:0] LEDG,
    output [17:0] LEDR
);

reg y;

always @(*) begin
    if (SW[2] == 0)
        y = SW[0];
    else
        y = SW[1];
end

assign LEDR = SW;
assign LEDG[0] = y;
assign LEDG[7:1] = 7'b0000000;

endmodule
