`timescale 1ns/1ps
// tl_fsm: 6-state Moore traffic-light controller (NS_G -> NS_Y -> ALL_R1 -> EW_G -> EW_Y -> ALL_R2)
//   Steers tl_timer via {load, load_val, dec} and shortens active green > T_SHORT on pedestrian request
module tl_fsm #(parameter [3:0] T_G     = 4'd8,
                parameter [3:0] T_Y     = 4'd2,
                parameter [3:0] T_R     = 4'd1,
                parameter [3:0] T_SHORT = 4'd2)
               (input            clk,
                input            rst_n,
                input            tick,
                input            ped,
                input      [3:0] t,
                input            last,
                output reg       load,
                output reg [3:0] load_val,
                output reg       dec,
                output reg [2:0] ns,
                output reg [2:0] ew,
                output     [2:0] state,
                output reg       req);
  localparam [2:0] NS_G   = 3'd0, NS_Y   = 3'd1, ALL_R1 = 3'd2,
                   EW_G   = 3'd3, EW_Y   = 3'd4, ALL_R2 = 3'd5;
  reg  [2:0] st, nx;
  reg        started;
  wire       green = (st == NS_G) || (st == EW_G);

  function [3:0] dur(input [2:0] s);
    begin
      case (s)
        NS_G, EW_G: dur = T_G;
        NS_Y, EW_Y: dur = T_Y;
        default:    dur = T_R;
      endcase
    end
  endfunction

  always @(*) begin
    case (st)
      NS_G:    nx = NS_Y;
      NS_Y:    nx = ALL_R1;
      ALL_R1:  nx = EW_G;
      EW_G:    nx = EW_Y;
      EW_Y:    nx = ALL_R2;
      ALL_R2:  nx = NS_G;
      default: nx = NS_G;
    endcase
  end

  always @(*) begin
    load     = 1'b0;
    load_val = dur(st);
    dec      = 1'b0;
    if (!started) begin
      load     = 1'b1;
      load_val = dur(st);
    end else if (tick) begin
      if (green && (req || ped) && (t > T_SHORT)) begin
        load     = 1'b1;
        load_val = T_SHORT;
      end else if (last) begin
        load     = 1'b1;
        load_val = dur(nx);
      end else begin
        dec      = 1'b1;
      end
    end
  end

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      st      <= NS_G;
      started <= 1'b0;
      req     <= 1'b0;
    end else begin
      if (!started) started <= 1'b1;
      if (ped)      req     <= 1'b1;
      if (tick && last) begin
        st <= nx;
        if (green) req <= 1'b0;
      end
    end
  end

  always @(*) begin
    ns = 3'b100;
    ew = 3'b100;
    case (st)
      NS_G:    begin ns = 3'b001; ew = 3'b100; end
      NS_Y:    begin ns = 3'b010; ew = 3'b100; end
      ALL_R1:  begin ns = 3'b100; ew = 3'b100; end
      EW_G:    begin ns = 3'b100; ew = 3'b001; end
      EW_Y:    begin ns = 3'b100; ew = 3'b010; end
      ALL_R2:  begin ns = 3'b100; ew = 3'b100; end
      default: begin ns = 3'b100; ew = 3'b100; end
    endcase
  end

  assign state = st;
endmodule
