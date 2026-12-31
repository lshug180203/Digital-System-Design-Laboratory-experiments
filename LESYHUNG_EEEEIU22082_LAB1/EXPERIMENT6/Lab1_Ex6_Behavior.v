
module Lab1_Ex6(
    input [17:0] SW,
    output [7:0] LEDG,
    output [17:0] LEDR
);

reg y;

always @(*) begin
    case ({SW[5], SW[4]})
        2'b00: y = SW[0];
        2'b01: y = SW[1];
        2'b10: y = SW[2];
        2'b11: y = SW[3];
        default: y = 1'b0;
    endcase
end

assign LEDR = SW;
assign LEDG[0] = y;
assign LEDG[7:1] = 7'b0000000;

endmodule
