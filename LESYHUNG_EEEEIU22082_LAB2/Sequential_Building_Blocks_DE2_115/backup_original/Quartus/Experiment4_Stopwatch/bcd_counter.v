// Parameterized BCD digit. co is a one-clock enable pulse: en && (q == MAX).
module bcd_counter #(parameter [3:0] MAX = 4'd9)
(
    input clk,
    input rst_n,
    input clr,
    input en,
    output reg [3:0] q,
    output co
);
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) q <= 4'd0;
        else if (clr) q <= 4'd0;
        else if (en) begin
            if (q == MAX) q <= 4'd0;
            else          q <= q + 4'd1;
        end
    end
    assign co = en && (q == MAX);
endmodule
