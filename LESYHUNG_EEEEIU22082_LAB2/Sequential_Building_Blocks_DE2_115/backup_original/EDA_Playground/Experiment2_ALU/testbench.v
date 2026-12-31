`timescale 1ns/1ps
module tb_lab2_ex2;
    reg [3:0] a,b; reg [2:0] op;
    wire [3:0] y; wire c,v,z,n;
    integer errors;
    alu4 dut(.a(a),.b(b),.op(op),.y(y),.c(c),.v(v),.z(z),.n(n));
    task check;
        input [3:0] aa,bb; input [2:0] oo; input [3:0] ey; input [3:0] enf; input [8*16-1:0] label;
        begin
            a=aa; b=bb; op=oo; #1;
            if ((y !== ey) || ({n,v,c,z} !== enf)) begin
                $display("FAIL %0s A=%h B=%h op=%b -> Y=%h NVCZ=%b expected Y=%h NVCZ=%b",label,a,b,op,y,{n,v,c,z},ey,enf); errors=errors+1;
            end else $display("PASS %0s Y=%h NVCZ=%b",label,y,{n,v,c,z});
        end
    endtask
    initial begin
        $dumpfile("lab2_ex2.vcd"); $dumpvars(0,tb_lab2_ex2);
        errors=0; a=0; b=0; op=0;
        check(4'h3,4'h4,3'b000,4'h7,4'b0000,"3+4");
        check(4'h7,4'h1,3'b000,4'h8,4'b1100,"7+1 overflow");
        check(4'h9,4'h8,3'b000,4'h1,4'b0110,"9+8 carry+overflow");
        check(4'h6,4'h6,3'b001,4'h0,4'b0011,"6-6 zero");
        check(4'h3,4'h5,3'b001,4'hE,4'b1000,"3-5 borrow");
        check(4'h8,4'h1,3'b001,4'h7,4'b0110,"8-1 overflow");
        check(4'hC,4'hA,3'b010,4'h8,4'b1000,"AND");
        check(4'hC,4'hA,3'b011,4'hE,4'b1000,"OR");
        check(4'hC,4'hA,3'b100,4'h6,4'b0000,"XOR");
        check(4'h5,4'h0,3'b101,4'hA,4'b1000,"NOT");
        check(4'h9,4'h0,3'b110,4'h2,4'b0010,"SHL");
        check(4'h9,4'h0,3'b111,4'h4,4'b0010,"SHR");
        if(errors==0) $display("PASS tb_lab2_ex2: all checks passed"); else $display("FAIL tb_lab2_ex2: %0d errors",errors);
        $finish;
    end
endmodule
