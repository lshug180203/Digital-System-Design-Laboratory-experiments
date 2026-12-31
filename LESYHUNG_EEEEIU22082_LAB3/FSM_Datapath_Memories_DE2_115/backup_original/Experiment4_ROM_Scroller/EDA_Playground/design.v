// DSD Lab 3 common blocks: active-low HEX decoder and single-clock tick generator.
// Verilog-2001. CLOCK_50 is the only clock; all slow events are clock-enable pulses.
module hex7seg(input [3:0] hex, output reg [6:0] seg);
  always @(*) begin
    case (hex)
      4'h0: seg = 7'b1000000;
      4'h1: seg = 7'b1111001;
      4'h2: seg = 7'b0100100;
      4'h3: seg = 7'b0110000;
      4'h4: seg = 7'b0011001;
      4'h5: seg = 7'b0010010;
      4'h6: seg = 7'b0000010;
      4'h7: seg = 7'b1111000;
      4'h8: seg = 7'b0000000;
      4'h9: seg = 7'b0010000;
      4'hA: seg = 7'b0001000;
      4'hB: seg = 7'b0000011;
      4'hC: seg = 7'b1000110;
      4'hD: seg = 7'b0100001;
      4'hE: seg = 7'b0000110;
      4'hF: seg = 7'b0001110;
      default: seg = 7'b1111111;
    endcase
  end
endmodule

module tick_gen #(parameter integer N = 50000000)
  (input clk, input rst_n, output reg tick);
  reg [31:0] count;
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      count <= 32'd0;
      tick  <= 1'b0;
    end else if (N <= 1) begin
      count <= 32'd0;
      tick  <= 1'b1;
    end else if (count == N-1) begin
      count <= 32'd0;
      tick  <= 1'b1;
    end else begin
      count <= count + 32'd1;
      tick  <= 1'b0;
    end
  end
endmodule

// DSD Lab 3 - Experiment 4: synchronous ROM and eight-digit message scroller.
module msg_rom #(parameter [31:0] STUDENT_ID=32'h00000000)
  (input clk, input [4:0] addr, output reg [6:0] q);
  localparam BL=7'b1111111, DASH=7'b0111111,
    cH=7'b0001001, cE=7'b0000110, cL=7'b1000111, cO=7'b1000000,
    cd=7'b0100001, cS=7'b0010010, cA=7'b0001000, cb=7'b0000011,
    c3=7'b0110000;

  function [6:0] digit_seg;
    input [3:0] d;
    begin
      case (d)
        4'h0: digit_seg=7'b1000000;
        4'h1: digit_seg=7'b1111001;
        4'h2: digit_seg=7'b0100100;
        4'h3: digit_seg=7'b0110000;
        4'h4: digit_seg=7'b0011001;
        4'h5: digit_seg=7'b0010010;
        4'h6: digit_seg=7'b0000010;
        4'h7: digit_seg=7'b1111000;
        4'h8: digit_seg=7'b0000000;
        4'h9: digit_seg=7'b0010000;
        4'hA: digit_seg=7'b0001000;
        4'hB: digit_seg=7'b0000011;
        4'hC: digit_seg=7'b1000110;
        4'hD: digit_seg=7'b0100001;
        4'hE: digit_seg=7'b0000110;
        default: digit_seg=7'b0001110;
      endcase
    end
  endfunction

  always @(posedge clk) begin
    case (addr)
      5'd0: q <= cH;
      5'd1: q <= cE;
      5'd2: q <= cL;
      5'd3: q <= cL;
      5'd4: q <= cO;
      5'd5: q <= BL;
      5'd6: q <= cd;
      5'd7: q <= cS;
      5'd8: q <= cd;
      5'd9: q <= BL;
      5'd10: q <= cL;
      5'd11: q <= cA;
      5'd12: q <= cb;
      5'd13: q <= c3;
      5'd14: q <= BL;
      5'd15: q <= DASH;
      5'd16: q <= BL;
      5'd17: q <= digit_seg(STUDENT_ID[31:28]);
      5'd18: q <= digit_seg(STUDENT_ID[27:24]);
      5'd19: q <= digit_seg(STUDENT_ID[23:20]);
      5'd20: q <= digit_seg(STUDENT_ID[19:16]);
      5'd21: q <= digit_seg(STUDENT_ID[15:12]);
      5'd22: q <= digit_seg(STUDENT_ID[11:8]);
      5'd23: q <= digit_seg(STUDENT_ID[7:4]);
      5'd24: q <= digit_seg(STUDENT_ID[3:0]);
      5'd25, 5'd26, 5'd27: q <= BL;
      default: q <= BL;
    endcase
  end
endmodule

module scroller #(parameter [4:0] LEN=5'd28, parameter [31:0] STUDENT_ID=32'h00000000)
  (input clk, input rst_n, input step, output [55:0] disp, output [4:0] addr_o);
  reg [4:0] addr;
  reg [55:0] sh;
  wire [6:0] ch;
  msg_rom #(.STUDENT_ID(STUDENT_ID)) u_rom (.clk(clk), .addr(addr), .q(ch));
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      addr <= 5'd0;
      sh <= {8{7'b1111111}};
    end else if (step) begin
      sh <= {sh[48:0], ch};
      if (addr == LEN-1'b1) addr <= 5'd0;
      else addr <= addr + 5'd1;
    end
  end
  assign disp = sh;
  assign addr_o = addr;
endmodule

module lab3_ex4 #(parameter integer CLK_HZ=50000000, parameter [31:0] STUDENT_ID=32'h00000000)
  (input CLOCK_50, input [3:0] KEY, input [17:0] SW,
   output [17:0] LEDR, output [8:0] LEDG,
   output [6:0] HEX0, HEX1, HEX2, HEX3, HEX4, HEX5, HEX6, HEX7);
  wire clk=CLOCK_50, rst_n=KEY[3];
  wire t1,t2,t4,t8,tick;
  wire [55:0] d;
  wire [4:0] a;
  tick_gen #(.N(CLK_HZ))   g1 (.clk(clk), .rst_n(rst_n), .tick(t1));
  tick_gen #(.N(CLK_HZ/2)) g2 (.clk(clk), .rst_n(rst_n), .tick(t2));
  tick_gen #(.N(CLK_HZ/4)) g4 (.clk(clk), .rst_n(rst_n), .tick(t4));
  tick_gen #(.N(CLK_HZ/8)) g8 (.clk(clk), .rst_n(rst_n), .tick(t8));
  assign tick = (SW[1:0]==2'd0) ? t1 : (SW[1:0]==2'd1) ? t2 : (SW[1:0]==2'd2) ? t4 : t8;
  scroller #(.LEN(5'd28), .STUDENT_ID(STUDENT_ID)) u_scroller
    (.clk(clk), .rst_n(rst_n), .step(tick & ~SW[2]), .disp(d), .addr_o(a));
  assign {HEX7,HEX6,HEX5,HEX4,HEX3,HEX2,HEX1,HEX0} = d;
  assign LEDR = {13'b0,a};
  assign LEDG = {8'b0,SW[2]};
endmodule
