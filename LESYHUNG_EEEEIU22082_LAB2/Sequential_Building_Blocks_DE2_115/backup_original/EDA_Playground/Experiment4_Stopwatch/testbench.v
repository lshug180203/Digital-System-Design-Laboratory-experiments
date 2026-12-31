`timescale 1ns/1ps
module tb_lab2_ex4;
    reg clk; reg [3:0] KEY; reg [17:0] SW;
    wire [17:0] LEDR; wire [8:0] LEDG;
    wire [6:0] HEX0,HEX1,HEX2,HEX3,HEX4,HEX5,HEX6,HEX7;
    integer errors; integer i;
    lab2_ex4 #(.CLK_HZ(1000), .STUDENT_ID(16'h1234)) dut(
        .CLOCK_50(clk),.KEY(KEY),.SW(SW),.LEDR(LEDR),.LEDG(LEDG),
        .HEX0(HEX0),.HEX1(HEX1),.HEX2(HEX2),.HEX3(HEX3),.HEX4(HEX4),.HEX5(HEX5),.HEX6(HEX6),.HEX7(HEX7));
    always #5 clk=~clk;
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

    function [3:0] digit;
        input [6:0] seg;
        begin
            case(seg)
                7'b1000000: digit=0; 7'b1111001: digit=1; 7'b0100100: digit=2;
                7'b0110000: digit=3; 7'b0011001: digit=4; 7'b0010010: digit=5;
                7'b0000010: digit=6; 7'b1111000: digit=7; 7'b0000000: digit=8;
                7'b0010000: digit=9; 7'b0001000: digit=10; 7'b0000011: digit=11;
                7'b1000110: digit=12; 7'b0100001: digit=13; 7'b0000110: digit=14;
                7'b0001110: digit=15; default: digit=4'hx;
            endcase
        end
    endfunction
    task cycles; input integer n; integer k; begin for(k=0;k<n;k=k+1) @(posedge clk); #1; end endtask
    task check_time; input [3:0] m10,m1,s10,s1; input [8*20-1:0] label;
        begin
            if ({digit(HEX3),digit(HEX2),digit(HEX1),digit(HEX0)} !== {m10,m1,s10,s1}) begin
                $display("FAIL %0s got %h%h:%h%h expected %h%h:%h%h",label,digit(HEX3),digit(HEX2),digit(HEX1),digit(HEX0),m10,m1,s10,s1); errors=errors+1;
            end else $display("PASS %0s = %h%h:%h%h",label,m10,m1,s10,s1);
        end
    endtask
    initial begin
        $dumpfile("lab2_ex4.vcd"); $dumpvars(0,tb_lab2_ex4);
        clk=0; KEY=4'hF; SW=0; errors=0;
        KEY[3]=0; #12; KEY[3]=1; SW[0]=1; SW[17]=1;
        cycles(601); // 60 accelerated one-second enables: 01:00
        check_time(0,1,0,0,"60 fast ticks -> 01:00");
        SW[0]=0; cycles(200);
        check_time(0,1,0,0,"stop holds display");
        KEY[0]=0; cycles(1); KEY[0]=1;
        check_time(0,0,0,0,"synchronous clear");
        // Reset all counters and the tick phase, then verify 59:59 -> 00:00 wrap in fast mode.
        KEY[3]=0; #2; KEY[3]=1; SW[0]=1; SW[17]=1;
        cycles(36001); // 3600 accelerated BCD ticks (60:00)
        check_time(0,0,0,0,"59:59 wraps to 00:00");
        if(errors==0) $display("PASS tb_lab2_ex4: stopwatch tests passed"); else $display("FAIL tb_lab2_ex4: %0d errors",errors);
        $finish;
    end
endmodule
