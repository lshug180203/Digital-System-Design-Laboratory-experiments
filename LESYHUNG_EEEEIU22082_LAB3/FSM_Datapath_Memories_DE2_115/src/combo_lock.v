`timescale 1ns/1ps
// combo_lock: 4-Digit Programmable Digital Combination Lock FSM + Code RAM (Lab 3 Section III Bonus 2)
//   Default code = 2-0-8-2 (EEEEIU22082); unlocks LEDG[8] on 4 matching digits;
//   locks out with alarm LEDR[17] after 3 consecutive wrong attempts; allows reprogramming when unlocked
module combo_lock #(parameter [15:0] INIT_CODE = 16'h2082)
                   (input            clk,
                    input            rst_n,
                    input            enter,
                    input            clear,
                    input            prog_mode,
                    input      [3:0] digit_in,
                    output           unlocked,
                    output           alarm,
                    output     [2:0] state,
                    output reg [1:0] idx,
                    output reg [1:0] tries,
                    output reg [3:0] stored_q);
  localparam [2:0] ST_ENTRY  = 3'd0,
                   ST_CHECK  = 3'd1,
                   ST_OPEN   = 3'd2,
                   ST_PROG   = 3'd3,
                   ST_ALARM  = 3'd4;

  reg [2:0] st;
  reg [3:0] code_ram [0:3];
  reg [3:0] pending_digit;
  reg       mismatch;

  // Synchronous read/write 4 x 4 code memory initialized on reset
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      code_ram[0] <= INIT_CODE[15:12];
      code_ram[1] <= INIT_CODE[11:8];
      code_ram[2] <= INIT_CODE[7:4];
      code_ram[3] <= INIT_CODE[3:0];
      stored_q    <= INIT_CODE[15:12];
    end else begin
      if (st == ST_PROG && enter)
        code_ram[idx] <= digit_in;
      stored_q <= code_ram[idx];
    end
  end

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      st            <= ST_ENTRY;
      idx           <= 2'd0;
      tries         <= 2'd0;
      mismatch      <= 1'b0;
      pending_digit <= 4'd0;
    end else if (clear) begin
      // Clear cancels current entry or locks an open lock (cannot bypass 3-strike ST_ALARM!)
      if (st != ST_ALARM) begin
        st       <= ST_ENTRY;
        idx      <= 2'd0;
        mismatch <= 1'b0;
      end
    end else begin
      case (st)
        ST_ENTRY: begin
          if (enter) begin
            pending_digit <= digit_in;
            st            <= ST_CHECK;
          end
        end
        ST_CHECK: begin
          // Compare latched digit against synchronous stored_q read from code_ram[idx]
          if (pending_digit != stored_q)
            mismatch <= 1'b1;
          if (idx == 2'd3) begin
            idx <= 2'd0;
            if (mismatch || (pending_digit != stored_q)) begin
              mismatch <= 1'b0;
              if (tries == 2'd2) begin
                tries <= 2'd3;
                st    <= ST_ALARM;
              end else begin
                tries <= tries + 2'd1;
                st    <= ST_ENTRY;
              end
            end else begin
              tries    <= 2'd0;
              mismatch <= 1'b0;
              st       <= ST_OPEN;
            end
          end else begin
            idx <= idx + 2'd1;
            st  <= ST_ENTRY;
          end
        end
        ST_OPEN: begin
          if (prog_mode) begin
            idx <= 2'd0;
            st  <= ST_PROG;
          end
        end
        ST_PROG: begin
          if (!prog_mode) begin
            idx <= 2'd0;
            st  <= ST_OPEN;
          end else if (enter) begin
            if (idx == 2'd3) begin
              idx <= 2'd0;
              st  <= ST_ENTRY; // lock immediately with newly programmed 4-digit code
            end else begin
              idx <= idx + 2'd1;
            end
          end
        end
        ST_ALARM: begin
          // Requires asynchronous master reset (rst_n) to clear 3-strike lockout
          st <= ST_ALARM;
        end
        default: st <= ST_ENTRY;
      endcase
    end
  end

  assign unlocked = (st == ST_OPEN) || (st == ST_PROG);
  assign alarm    = (st == ST_ALARM);
  assign state    = st;
endmodule
