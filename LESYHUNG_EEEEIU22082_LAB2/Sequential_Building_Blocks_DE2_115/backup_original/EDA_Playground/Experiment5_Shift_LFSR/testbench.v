`timescale 1ns/1ps
module tb_lab2_ex5;
    reg clk, rst_n, en, load; reg [7:0] seed; wire [7:0] q;
    reg kr_en; wire [17:0] kr_q;
    integer errors, i;
    reg [255:0] seen;
    lfsr8 u_lfsr(.clk(clk),.rst_n(rst_n),.en(en),.load(load),.seed(seed),.q(q));
    knight_rider #(18) u_kr(.clk(clk),.rst_n(rst_n),.en(kr_en),.q(kr_q));
    always #5 clk=~clk;
    task step_lfsr; begin @(posedge clk); #1; end endtask
    task step_kr; begin @(posedge clk); #1; end endtask
    reg [7:0] expected [0:11];
    initial begin
        $dumpfile("lab2_ex5.vcd"); $dumpvars(0,tb_lab2_ex5);
        clk=0; rst_n=0; en=0; load=0; seed=0; kr_en=0; errors=0;
        expected[0]=8'h01; expected[1]=8'h02; expected[2]=8'h04; expected[3]=8'h08;
        expected[4]=8'h11; expected[5]=8'h23; expected[6]=8'h47; expected[7]=8'h8E;
        expected[8]=8'h1C; expected[9]=8'h38; expected[10]=8'h71; expected[11]=8'hE2;
        #12; rst_n=1; #1;
        if(q!==8'h01 || kr_q!==18'h00001) begin $display("FAIL reset seeds"); errors=errors+1; end
        en=1;
        for(i=1;i<12;i=i+1) begin step_lfsr(); if(q!==expected[i]) begin $display("FAIL LFSR step %0d got %h expected %h",i,q,expected[i]); errors=errors+1; end end
        en=0; load=1; seed=8'h00; step_lfsr();
        if(q!==8'h01) begin $display("FAIL zero seed rejected: got %h",q); errors=errors+1; end
        seed=8'hB8; step_lfsr();
        if(q!==8'hB8) begin $display("FAIL seed load B8 got %h",q); errors=errors+1; end
        // Check the maximal-length cycle: all 255 non-zero states exactly once.
        seed=8'h01; step_lfsr(); load=0; en=1; seen=256'b0;
        for(i=0;i<255;i=i+1) begin
            if(q==8'h00 || seen[q]) begin $display("FAIL LFSR repeated/zero state at index %0d q=%h",i,q); errors=errors+1; end
            seen[q]=1'b1;
            step_lfsr();
        end
        if(q!==8'h01) begin $display("FAIL LFSR period expected 255, returned to %h",q); errors=errors+1; end
        // Knight Rider forward to bit 17, reverse, and return to bit 0.
        en=0; kr_en=1;
        for(i=1;i<=17;i=i+1) begin
            step_kr();
            if(kr_q !== (18'b1 << i)) begin $display("FAIL Knight Rider forward %0d got %h",i,kr_q); errors=errors+1; end
        end
        step_kr(); if(kr_q !== (18'b1 << 16)) begin $display("FAIL Knight Rider reverse at MSB"); errors=errors+1; end
        for(i=15;i>=0;i=i-1) begin
            step_kr();
            if(kr_q !== (18'b1 << i)) begin $display("FAIL Knight Rider return %0d got %h",i,kr_q); errors=errors+1; end
        end
        if(errors==0) $display("PASS tb_lab2_ex5: LFSR sequence, seed guard and Knight Rider verified"); else $display("FAIL tb_lab2_ex5: %0d errors",errors);
        $finish;
    end
endmodule
