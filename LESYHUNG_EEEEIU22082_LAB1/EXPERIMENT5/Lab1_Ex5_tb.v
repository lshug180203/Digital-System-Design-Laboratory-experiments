
`timescale 1ns/1ps

module Lab1_Ex5_tb;

reg i0, i1, sel;
wire y;

integer i;
integer errors;

Lab1_Ex5 DUT(
    .i0(i0),
    .i1(i1),
    .sel(sel),
    .y(y)
);

initial begin
    errors = 0;

    for (i = 0; i < 8; i = i + 1) begin
        {i0, i1, sel} = i;
        #10;

        if (y !== (sel ? i1 : i0)) begin
            errors = errors + 1;
            $display("ERROR: i0=%b i1=%b sel=%b y=%b",
                     i0, i1, sel, y);
        end
    end

    if (errors == 0)
        $display("DATAFLOW: ALL 8 TESTS PASSED!");
    else
        $display("DATAFLOW: %d ERRORS!", errors);

    $finish;
end

endmodule
