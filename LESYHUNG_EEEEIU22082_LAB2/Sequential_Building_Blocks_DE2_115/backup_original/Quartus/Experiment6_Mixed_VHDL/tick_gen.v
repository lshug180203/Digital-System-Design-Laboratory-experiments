// One-clock-wide clock-enable pulse every N input clock cycles.
module tick_gen #(parameter integer N = 50_000_000)
(input clk, input rst_n, output reg tick);
    localparam W = (N > 1) ? $clog2(N) : 1;
    reg [W-1:0] cnt;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            cnt  <= {W{1'b0}};
            tick <= 1'b0;
        end else begin
            tick <= 1'b0;
            if (cnt == N-1) begin
                cnt  <= {W{1'b0}};
                tick <= 1'b1;
            end else begin
                cnt <= cnt + 1'b1;
            end
        end
    end
endmodule
