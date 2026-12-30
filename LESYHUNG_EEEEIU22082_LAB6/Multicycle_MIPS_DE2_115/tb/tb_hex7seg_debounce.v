// tb_hex7seg_debounce: LAB 0 - self-checking verification of hex7seg (all 16 digits,
//   active-low {g,f,e,d,c,b,a}) and debounce (2-FF sync, glitch rejection, stable accept)
module tb_hex7seg_debounce;
  reg  [3:0] x = 0;
  wire [6:0] seg;
  reg        clk = 0, btn = 0;
  wire       q;
  integer    i, errors = 0;

  reg [6:0] exp_seg [0:15];

  hex7seg      u_hex (x, seg);
  debounce #(2) u_db (clk, btn, q);   // N=2 -> stable for 4 clocks

  always #5 clk = ~clk;

  initial begin
    exp_seg[0]  = 7'b1000000; exp_seg[1]  = 7'b1111001;
    exp_seg[2]  = 7'b0100100; exp_seg[3]  = 7'b0110000;
    exp_seg[4]  = 7'b0011001; exp_seg[5]  = 7'b0010010;
    exp_seg[6]  = 7'b0000010; exp_seg[7]  = 7'b1111000;
    exp_seg[8]  = 7'b0000000; exp_seg[9]  = 7'b0010000;
    exp_seg[10] = 7'b0001000; exp_seg[11] = 7'b0000011;
    exp_seg[12] = 7'b1000110; exp_seg[13] = 7'b0100001;
    exp_seg[14] = 7'b0000110; exp_seg[15] = 7'b0001110;

    $dumpfile("hex7seg_debounce.vcd");
    $dumpvars(0, tb_hex7seg_debounce);

    // 1) Exhaustive hex7seg check (0..F)
    for (i = 0; i < 16; i = i + 1) begin
      x = i[3:0]; #2;
      if (seg !== exp_seg[i]) begin
        $display("ERROR hex7seg x=%h -> seg=%b (exp %b)", x, seg, exp_seg[i]);
        errors = errors + 1;
      end else
        $display("ok  hex7seg x=%h -> seg=%b", x, seg);
    end

    // 2) Debouncer glitch rejection: short 2-cycle bounce must NOT change q
    repeat (4) @(posedge clk); #1;
    if (q !== 1'b0) begin $display("ERROR debounce initial q=%b", q); errors = errors + 1; end
    btn = 1; repeat (2) @(posedge clk);
    btn = 0; repeat (4) @(posedge clk); #1;
    if (q !== 1'b0) begin $display("ERROR debounce accepted short glitch"); errors = errors + 1; end
    else $display("ok  debounce rejected 2-cycle bounce (q=0)");

    // 3) Debouncer stable press: hold high for 8 cycles -> q must become 1
    btn = 1; repeat (8) @(posedge clk); #1;
    if (q !== 1'b1) begin $display("ERROR debounce failed to accept stable 1"); errors = errors + 1; end
    else $display("ok  debounce accepted stable high (q=1)");

    // 4) Debouncer release bounce rejection + stable release
    btn = 0; repeat (2) @(posedge clk);
    btn = 1; repeat (4) @(posedge clk); #1;
    if (q !== 1'b1) begin $display("ERROR debounce dropped on short release glitch"); errors = errors + 1; end
    else $display("ok  debounce rejected release glitch (q=1)");

    btn = 0; repeat (8) @(posedge clk); #1;
    if (q !== 1'b0) begin $display("ERROR debounce failed to release to 0"); errors = errors + 1; end
    else $display("ok  debounce accepted stable low (q=0)");

    $display("hex7seg_debounce: %0d errors -> %s", errors, errors ? "FAIL" : "PASS");
    $finish;
  end
endmodule
