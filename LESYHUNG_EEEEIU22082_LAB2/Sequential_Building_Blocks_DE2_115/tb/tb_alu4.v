`timescale 1ns/1ps
// tb_alu4: Directed 12-row manual verification + exhaustive 2,048-vector (16x16x8) sweep
module tb_alu4;
  reg  [3:0] a, b, exp_y;
  reg  [2:0] op;
  reg  [3:0] exp_nvcz;
  wire [3:0] y;
  wire       c, v, z, n;
  wire [3:0] nvcz = {n, v, c, z};
  integer    ia, ib, iop, tests = 0, errors = 0;

  alu4 dut (.a(a), .b(b), .op(op), .y(y), .c(c), .v(v), .z(z), .n(n));

  task check_vec(input [3:0] aa, input [3:0] bb, input [2:0] oo,
                 input [3:0] ey, input [3:0] ef, input [8*22-1:0] tag);
    begin
      a = aa; b = bb; op = oo; exp_y = ey; exp_nvcz = ef;
      #5;
      tests = tests + 1;
      if (y !== ey || nvcz !== ef) begin
        $display("ERROR %0s: A=%h B=%h op=%b -> Y=%h NVCZ=%b (exp Y=%h NVCZ=%b)",
                 tag, a, b, op, y, nvcz, ey, ef);
        errors = errors + 1;
      end
    end
  endtask

  reg [4:0] tmp;
  reg [3:0] ry;
  reg       rc, rv, rz, rn;

  initial begin
    $dumpfile("alu4.vcd");
    $dumpvars(0, tb_alu4);
    // Part 1: 12 manual test table rows (0..60 ns window for clean waveform inspection)
    check_vec(4'h3, 4'h4, 3'b000, 4'h7, 4'b0000, "ADD 3+4");
    check_vec(4'h7, 4'h1, 3'b000, 4'h8, 4'b1100, "ADD 7+1 ovf");
    check_vec(4'h9, 4'h8, 3'b000, 4'h1, 4'b0110, "ADD 9+8 c+v");
    check_vec(4'h6, 4'h6, 3'b001, 4'h0, 4'b0011, "SUB 6-6 zero");
    check_vec(4'h3, 4'h5, 3'b001, 4'hE, 4'b1000, "SUB 3-5 borrow");
    check_vec(4'h8, 4'h1, 3'b001, 4'h7, 4'b0110, "SUB 8-1 ovf");
    check_vec(4'hC, 4'hA, 3'b010, 4'h8, 4'b1000, "AND C&A");
    check_vec(4'hC, 4'hA, 3'b011, 4'hE, 4'b1000, "OR  C|A");
    check_vec(4'hC, 4'hA, 3'b100, 4'h6, 4'b0000, "XOR C^A");
    check_vec(4'h5, 4'h0, 3'b101, 4'hA, 4'b1000, "NOT ~5");
    check_vec(4'h9, 4'h0, 3'b110, 4'h2, 4'b0010, "SHL 9<<1");
    check_vec(4'h9, 4'h0, 3'b111, 4'h4, 4'b0010, "SHR 9>>1");

    // Part 2: Exhaustive 2,048-combination golden-reference sweep
    for (iop = 0; iop < 8; iop = iop + 1) begin
      for (ia = 0; ia < 16; ia = ia + 1) begin
        for (ib = 0; ib < 16; ib = ib + 1) begin
          a = ia[3:0]; b = ib[3:0]; op = iop[2:0];
          tmp = 5'd0; ry = 4'd0; rc = 1'b0; rv = 1'b0;
          case (op)
            3'b000: begin
              tmp = {1'b0, a} + {1'b0, b};
              ry = tmp[3:0]; rc = tmp[4];
              rv = (~(a[3] ^ b[3])) & (ry[3] ^ a[3]);
            end
            3'b001: begin
              tmp = {1'b0, a} + {1'b0, ~b} + 5'd1;
              ry = tmp[3:0]; rc = tmp[4];
              rv = (a[3] ^ b[3]) & (ry[3] ^ a[3]);
            end
            3'b010: ry = a & b;
            3'b011: ry = a | b;
            3'b100: ry = a ^ b;
            3'b101: ry = ~a;
            3'b110: begin ry = {a[2:0], 1'b0}; rc = a[3]; end
            3'b111: begin ry = {1'b0, a[3:1]}; rc = a[0]; end
          endcase
          rz = (ry == 4'd0);
          rn = ry[3];
          exp_y = ry; exp_nvcz = {rn, rv, rc, rz};
          #1;
          tests = tests + 1;
          if (y !== ry || nvcz !== exp_nvcz) begin
            $display("ERROR sweep op=%b a=%h b=%h -> y=%h nvcz=%b (exp %h %b)",
                     op, a, b, y, nvcz, ry, exp_nvcz);
            errors = errors + 1;
          end
        end
      end
    end
    $display("alu4: %0d tests (12 manual + 2048 exhaustive), %0d errors -> %s",
             tests, errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
