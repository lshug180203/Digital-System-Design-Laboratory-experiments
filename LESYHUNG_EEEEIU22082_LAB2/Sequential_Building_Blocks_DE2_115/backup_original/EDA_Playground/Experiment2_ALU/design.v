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

// DSD Lab 2 - Experiment 2: 4-bit ALU with status flags Z, C, V, N.
module alu4 (
    input [3:0] a,
    input [3:0] b,
    input [2:0] op,
    output reg [3:0] y,
    output reg c,
    output reg v,
    output z,
    output n
);
    reg [4:0] t;
    always @(*) begin
        t = 5'b0;
        y = 4'b0;
        c = 1'b0;
        v = 1'b0;
        case (op)
            3'b000: begin // ADD
                t = {1'b0, a} + {1'b0, b};
                y = t[3:0];
                c = t[4];
                v = (~(a[3] ^ b[3])) & (y[3] ^ a[3]);
            end
            3'b001: begin // SUB: A + ~B + 1; C=1 means no borrow
                t = {1'b0, a} + {1'b0, ~b} + 5'd1;
                y = t[3:0];
                c = t[4];
                v = (a[3] ^ b[3]) & (y[3] ^ a[3]);
            end
            3'b010: y = a & b;
            3'b011: y = a | b;
            3'b100: y = a ^ b;
            3'b101: y = ~a;
            3'b110: begin y = a << 1; c = a[3]; end
            3'b111: begin y = a >> 1; c = a[0]; end
            default: begin y = 4'b0; c = 1'b0; v = 1'b0; end
        endcase
    end
    assign z = (y == 4'b0000);
    assign n = y[3];
endmodule

module lab2_ex2 (
    input CLOCK_50,
    input [3:0] KEY,
    input [17:0] SW,
    output [17:0] LEDR,
    output [8:0] LEDG,
    output [6:0] HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7
);
    wire [3:0] a = SW[3:0];
    wire [3:0] b = SW[7:4];
    wire [2:0] op = SW[10:8];
    wire [3:0] y;
    wire c, v, z, n;

    alu4 u_alu (.a(a), .b(b), .op(op), .y(y), .c(c), .v(v), .z(z), .n(n));

    assign LEDR = {7'b0, SW[10:0]};
    assign LEDG = {5'b0, n, v, c, z};
    hex7seg h0 (.hex(y),          .seg(HEX0));
    hex7seg h2 (.hex({1'b0, op}), .seg(HEX2));
    hex7seg h4 (.hex(b),          .seg(HEX4));
    hex7seg h6 (.hex(a),          .seg(HEX6));
    assign HEX1 = 7'h7F, HEX3 = 7'h7F, HEX5 = 7'h7F, HEX7 = 7'h7F;
endmodule
