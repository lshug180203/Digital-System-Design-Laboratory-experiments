// DSD Lab 2 shared module: active-low seven-segment decoder.
// seg[0]=a ... seg[6]=g; 0 lights a segment.
module hex7seg(input [3:0] hex, output reg [6:0] seg);
    always @(*) begin
        case (hex)
            4'h0: seg = 7'b1000000;
            4'h1: seg = 7'b1111001;
            4'h2: seg = 7'b0100100;
            4'h3: seg = 7'b0110000;
            4'h4: seg = 7'b0011001;
            4'h5: seg = 7'b0010010;
            4'h6: seg = 7'b0000010;
            4'h7: seg = 7'b1111000;
            4'h8: seg = 7'b0000000;
            4'h9: seg = 7'b0010000;
            4'hA: seg = 7'b0001000;
            4'hB: seg = 7'b0000011; // lowercase b
            4'hC: seg = 7'b1000110;
            4'hD: seg = 7'b0100001; // lowercase d
            4'hE: seg = 7'b0000110;
            4'hF: seg = 7'b0001110;
            default: seg = 7'b1111111;
        endcase
    end
endmodule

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

// DSD Lab 2 - Experiment 4: clock enables, BCD counters and MM:SS stopwatch.
module lab2_ex4 #(parameter integer CLK_HZ = 50_000_000,
                  parameter [15:0] STUDENT_ID = 16'h1234)
(
    input CLOCK_50,
    input [3:0] KEY,
    input [17:0] SW,
    output [17:0] LEDR,
    output [8:0] LEDG,
    output [6:0] HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7
);
    wire clk = CLOCK_50;
    wire rst_n = KEY[3];
    wire clr = ~KEY[0];
    wire run = SW[0];
    wire tick_1hz, tick_100hz, tick;
    wire [3:0] s0, s1, m0, m1;
    wire c0, c1, c2, c3;
    reg blink;

    tick_gen #(.N(CLK_HZ))       t1 (.clk(clk), .rst_n(rst_n), .tick(tick_1hz));
    tick_gen #(.N(CLK_HZ / 100)) t2 (.clk(clk), .rst_n(rst_n), .tick(tick_100hz));
    assign tick = SW[17] ? tick_100hz : tick_1hz;

    bcd_counter #(.MAX(4'd9)) sec_ones (.clk(clk), .rst_n(rst_n), .clr(clr), .en(tick & run), .q(s0), .co(c0));
    bcd_counter #(.MAX(4'd5)) sec_tens (.clk(clk), .rst_n(rst_n), .clr(clr), .en(c0),       .q(s1), .co(c1));
    bcd_counter #(.MAX(4'd9)) min_ones (.clk(clk), .rst_n(rst_n), .clr(clr), .en(c1),       .q(m0), .co(c2));
    bcd_counter #(.MAX(4'd5)) min_tens (.clk(clk), .rst_n(rst_n), .clr(clr), .en(c2),       .q(m1), .co(c3));

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) blink <= 1'b0;
        else if (tick & run) blink <= ~blink;
    end

    assign LEDR = {17'b0, run};
    assign LEDG = {8'b0, blink};
    hex7seg h0 (.hex(s0), .seg(HEX0));
    hex7seg h1 (.hex(s1), .seg(HEX1));
    hex7seg h2 (.hex(m0), .seg(HEX2));
    hex7seg h3 (.hex(m1), .seg(HEX3));
    hex7seg h4 (.hex(STUDENT_ID[3:0]),   .seg(HEX4));
    hex7seg h5 (.hex(STUDENT_ID[7:4]),   .seg(HEX5));
    hex7seg h6 (.hex(STUDENT_ID[11:8]),  .seg(HEX6));
    hex7seg h7 (.hex(STUDENT_ID[15:12]), .seg(HEX7));
endmodule
