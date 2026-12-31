`timescale 1ns/1ps
// alu4: 4-bit Arithmetic Logic Unit with status flags (N, V, C, Z)
//   op  | operation | Y             | C (carry / no-borrow) | V (signed overflow)
//   000 | ADD       | a + b         | carry out             | (~(a[3]^b[3])) & (y[3]^a[3])
//   001 | SUB       | a + ~b + 1    | 1 = no borrow (a>=b)  | (a[3]^b[3]) & (y[3]^a[3])
//   010 | AND       | a & b         | 0                     | 0
//   011 | OR        | a | b         | 0                     | 0
//   100 | XOR       | a ^ b         | 0                     | 0
//   101 | NOT       | ~a            | 0                     | 0
//   110 | SHL       | a << 1        | a[3]                  | 0
//   111 | SHR       | a >> 1 (log.) | a[0]                  | 0
module alu4 (input      [3:0] a,
             input      [3:0] b,
             input      [2:0] op,
             output reg [3:0] y,
             output reg       c,
             output reg       v,
             output           z,
             output           n);
  reg [4:0] t;

  always @(*) begin
    t = 5'b0;
    y = 4'b0;
    c = 1'b0;
    v = 1'b0;
    case (op)
      3'b000: begin
        t = {1'b0, a} + {1'b0, b};
        y = t[3:0];
        c = t[4];
        v = (~(a[3] ^ b[3])) & (y[3] ^ a[3]);
      end
      3'b001: begin
        t = {1'b0, a} + {1'b0, ~b} + 5'd1;
        y = t[3:0];
        c = t[4];
        v = (a[3] ^ b[3]) & (y[3] ^ a[3]);
      end
      3'b010: y = a & b;
      3'b011: y = a | b;
      3'b100: y = a ^ b;
      3'b101: y = ~a;
      3'b110: begin
        y = {a[2:0], 1'b0};
        c = a[3];
      end
      3'b111: begin
        y = {1'b0, a[3:1]};
        c = a[0];
      end
      default: begin
        y = 4'b0;
        c = 1'b0;
        v = 1'b0;
      end
    endcase
  end

  assign z = (y == 4'b0000);
  assign n = y[3];
endmodule
