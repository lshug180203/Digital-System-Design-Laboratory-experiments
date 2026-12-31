
module Lab1_Ex5(
    input i0, i1, sel,
    output y
);

wire net1, net2, net3;

not G1(net1, sel);
and G2(net3, i0, net1);
and G3(net2, i1, sel);
or G4(y, net3, net2);

endmodule