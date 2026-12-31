`timescale 1ns/1ps
module tb_lab2_ex3;
    reg [3:0] KEY; reg [17:0] SW;
    wire [17:0] LEDR; wire [8:0] LEDG;
    wire [6:0] HEX0,HEX1,HEX2,HEX3,HEX4,HEX5,HEX6,HEX7;
    integer errors;
    lab2_ex3 dut(.CLOCK_50(1'b0),.KEY(KEY),.SW(SW),.LEDR(LEDR),.LEDG(LEDG),
        .HEX0(HEX0),.HEX1(HEX1),.HEX2(HEX2),.HEX3(HEX3),.HEX4(HEX4),.HEX5(HEX5),.HEX6(HEX6),.HEX7(HEX7));
    task press_clock;
        begin KEY[0]=0; #2; KEY[0]=1; #2; end
    endtask
    initial begin
        $dumpfile("lab2_ex3.vcd"); $dumpvars(0,tb_lab2_ex3);
        errors=0; KEY=4'b1111; SW=0;
        KEY[1]=0; #2; // asynchronous reset active
        if(LEDR[1]!==0 || LEDR[17:10]!==0) begin $display("FAIL async reset"); errors=errors+1; end
        KEY[1]=1; SW[1]=1; SW[0]=0; #1;
        SW[0]=1; #1;
        if(LEDR[0]!==1 || LEDR[1]!==0 || LEDR[2]!==0) begin $display("FAIL latch transparent / FF hold"); errors=errors+1; end
        SW[1]=0; SW[0]=0; #1;
        if(LEDR[0]!==1) begin $display("FAIL latch hold"); errors=errors+1; end
        SW[0]=1; SW[2]=1; SW[17:10]=8'hA5; press_clock();
        if(LEDR[1]!==1 || LEDR[2]!==1 || LEDR[17:10]!==8'hA5) begin $display("FAIL clocked load"); errors=errors+1; end
        SW[0]=0; SW[17:10]=8'h5A; #2;
        if(LEDR[1]!==1 || LEDR[2]!==1 || LEDR[17:10]!==8'hA5) begin $display("FAIL edge/enable hold"); errors=errors+1; end
        KEY[1]=0; #1;
        if(LEDR[1]!==0 || LEDR[2]!==1 || LEDR[17:10]!==0) begin $display("FAIL async reset without clock"); errors=errors+1; end
        press_clock();
        if(LEDR[2]!==0) begin $display("FAIL synchronous reset at edge"); errors=errors+1; end
        KEY[1]=1; SW[2]=0; SW[17:10]=8'h3C; press_clock();
        if(LEDR[17:10]!==0) begin $display("FAIL register enable off"); errors=errors+1; end
        SW[2]=1; press_clock();
        if(LEDR[17:10]!==8'h3C) begin $display("FAIL register enable on"); errors=errors+1; end
        if(errors==0) $display("PASS tb_lab2_ex3: latch, async reset, sync reset and enable verified");
        else $display("FAIL tb_lab2_ex3: %0d errors",errors);
        $finish;
    end
endmodule
