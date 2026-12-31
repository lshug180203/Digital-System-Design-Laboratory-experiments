`timescale 1ns/1ps
// recorder: 3-state (REC, WRITE, PLAY) controller FSM + address/length datapath for Lab 3 Exp 5
//   clear has top priority; PLAY entered only when len > 0; recording stops when full (len == 16)
module recorder (input            clk,
                 input            rst_n,
                 input            mode,
                 input            store,
                 input            clear,
                 input            tick,
                 output reg       we,
                 output reg [3:0] addr,
                 output reg [4:0] len,
                 output     [1:0] state);
  localparam [1:0] REC = 2'd0, WRITE = 2'd1, PLAY = 2'd2;
  reg [1:0] st;

  always @(*) begin
    we = (st == WRITE) && !clear;
  end

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      st   <= REC;
      addr <= 4'd0;
      len  <= 5'd0;
    end else if (clear) begin
      st   <= REC;
      addr <= 4'd0;
      len  <= 5'd0;
    end else begin
      case (st)
        REC: begin
          if (mode && (len != 5'd0)) begin
            st   <= PLAY;
            addr <= 4'd0;
          end else if (!mode && store && (len < 5'd16)) begin
            st   <= WRITE;
          end
        end
        WRITE: begin
          if (len < 5'd16) begin
            addr <= addr + 4'd1;
            len  <= len + 5'd1;
          end
          st <= REC;
        end
        PLAY: begin
          if (!mode) begin
            st   <= REC;
            addr <= len[3:0];
          end else if (tick && (len != 5'd0)) begin
            if ({1'b0, addr} == (len - 5'd1)) addr <= 4'd0;
            else                              addr <= addr + 4'd1;
          end
        end
        default: begin
          st   <= REC;
          addr <= 4'd0;
          len  <= 5'd0;
        end
      endcase
    end
  end

  assign state = st;
endmodule
