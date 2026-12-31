`timescale 1ns/1ps
module tb_lab2_ex1;
    reg [17:0] SW;
    wire [17:0] LEDR; wire [8:0] LEDG;
    wire [6:0] HEX0,HEX1,HEX2,HEX3,HEX4,HEX5,HEX6,HEX7;
    integer errors;
    reg [3:0] x;
    wire [6:0] raw_seg;
    lab2_ex1 #(.STUDENT_ID(16'h1234)) dut(
        .CLOCK_50(1'b0), .KEY(4'hF), .SW(SW), .LEDR(LEDR), .LEDG(LEDG),
        .HEX0(HEX0),.HEX1(HEX1),.HEX2(HEX2),.HEX3(HEX3),
        .HEX4(HEX4),.HEX5(HEX5),.HEX6(HEX6),.HEX7(HEX7));
    hex7seg u_all_digits(.hex(x), .seg(raw_seg));
function [6:0] seg_of;
    input [3:0] x;
    begin
        case (x)
            4'h0: seg_of=7'b1000000; 4'h1: seg_of=7'b1111001;
            4'h2: seg_of=7'b0100100; 4'h3: seg_of=7'b0110000;
            4'h4: seg_of=7'b0011001; 4'h5: seg_of=7'b0010010;
            4'h6: seg_of=7'b0000010; 4'h7: seg_of=7'b1111000;
            4'h8: seg_of=7'b0000000; 4'h9: seg_of=7'b0010000;
            4'hA: seg_of=7'b0001000; 4'hB: seg_of=7'b0000011;
            4'hC: seg_of=7'b1000110; 4'hD: seg_of=7'b0100001;
            4'hE: seg_of=7'b0000110; 4'hF: seg_of=7'b0001110;
            default: seg_of=7'b1111111;
        endcase
    end
endfunction

    task check_digit;
        input [6:0] got; input [3:0] exp; input [8*20-1:0] label;
        begin #1; if (got !== seg_of(exp)) begin
            $display("FAIL %0s got=%b expected=%b", label, got, seg_of(exp)); errors=errors+1;
        end else $display("PASS %0s = %h", label, exp); end
    endtask
    integer i;
    initial begin
        $dumpfile("lab2_ex1.vcd"); $dumpvars(0,tb_lab2_ex1);
        errors=0; SW=0; x=0; #2;
        for(i=0;i<16;i=i+1) begin x=i; #1; if(raw_seg !== seg_of(i)) begin $display("FAIL decoder %h",i); errors=errors+1; end end
        SW[15:0]=16'h0000; SW[17]=0; #1;
        check_digit(HEX0,0,"HEX0 zero"); check_digit(HEX1,0,"HEX1 zero");
        SW[15:0]=16'h1234; #1;
        check_digit(HEX3,1,"HEX3 1"); check_digit(HEX2,2,"HEX2 2");
        check_digit(HEX1,3,"HEX1 3"); check_digit(HEX0,4,"HEX0 4");
        check_digit(HEX7,1,"ID HEX7"); check_digit(HEX6,2,"ID HEX6");
        check_digit(HEX5,3,"ID HEX5"); check_digit(HEX4,4,"ID HEX4");
        SW[15:0]=16'hABCD; #1;
        check_digit(HEX3,10,"HEX3 A"); check_digit(HEX2,11,"HEX2 b");
        check_digit(HEX1,12,"HEX1 C"); check_digit(HEX0,13,"HEX0 d");
        SW[15:0]=16'h0F96; #1;
        check_digit(HEX3,0,"HEX3 0"); check_digit(HEX2,15,"HEX2 F");
        check_digit(HEX1,9,"HEX1 9"); check_digit(HEX0,6,"HEX0 6");
        SW[17]=1; #1;
        if ({HEX3,HEX2,HEX1,HEX0} !== {4{7'h7F}}) begin $display("FAIL blanking"); errors=errors+1; end
        else $display("PASS SW17 blanks HEX3..HEX0");
        if(LEDR !== SW) begin $display("FAIL LEDR switch monitor"); errors=errors+1; end
        if(errors==0) $display("PASS tb_lab2_ex1: all checks passed"); else $display("FAIL tb_lab2_ex1: %0d errors",errors);
        $finish;
    end
endmodule
