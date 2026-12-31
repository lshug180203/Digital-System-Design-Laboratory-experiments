
module Lab1_Ex5(
    input i0, i1, sel,
    output y
);

assign y = (i0 & ~sel) | (i1 & sel);

endmodule
