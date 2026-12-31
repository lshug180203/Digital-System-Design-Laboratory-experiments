`timescale 1ns/1ps
// lab3_bonus_lock: Lab 3 Section III Bonus Extension (Switch Debouncer + 4-Digit Combination Lock)
//   Default code = 2-0-8-2 (EEEEIU22082); enter digit via KEY[1] OR debounced slide switch SW[16];
//   SW[3:0] = digit, KEY[0] = clear/re-lock, SW[17] = reprogram mode when unlocked;
//   LEDG[8] = unlocked, LEDR[17] = 3-strike alarm lockout
module lab3_bonus_lock #(parameter integer STABLE_CLKS = 500_000,
                         parameter [15:0]  INIT_CODE   = 16'h2082)
                        (input         CLOCK_50,
                         /* verilator lint_off UNUSEDSIGNAL */
                         input  [3:0]  KEY,
                         input  [17:0] SW,
                         /* verilator lint_on UNUSEDSIGNAL */
                         output [17:0] LEDR,
                         output [8:0]  LEDG,
                         output [6:0]  HEX0, HEX1, HEX2, HEX3,
                         output [6:0]  HEX4, HEX5, HEX6, HEX7);
  wire       clk   = CLOCK_50;
  wire       rst_n = KEY[3];
  /* verilator lint_off UNUSEDSIGNAL */
  wire       key_enter, key_clear, held1, held0, sw_clean, sw_enter;
  wire [3:0] stored_q;
  /* verilator lint_on UNUSEDSIGNAL */
  wire       unlocked, alarm;
  wire [2:0] st;
  wire [1:0] idx, tries;

  key_pulse                          u_enter (.clk(clk), .rst_n(rst_n), .key_n(KEY[1]), .pulse(key_enter), .pressed(held1));
  key_pulse                          u_clear (.clk(clk), .rst_n(rst_n), .key_n(KEY[0]), .pulse(key_clear), .pressed(held0));
  sw_debounce #(.STABLE_CLKS(STABLE_CLKS)) u_swdb (.clk(clk), .rst_n(rst_n), .sw_in(SW[16]), .clean(sw_clean), .rise_pulse(sw_enter));

  combo_lock #(.INIT_CODE(INIT_CODE)) u_lock (
    .clk(clk), .rst_n(rst_n), .enter(key_enter | sw_enter), .clear(key_clear),
    .prog_mode(SW[17]), .digit_in(SW[3:0]),
    .unlocked(unlocked), .alarm(alarm), .state(st),
    .idx(idx), .tries(tries), .stored_q(stored_q)
  );

  assign LEDR = {alarm, 12'b0, sw_clean, SW[3:0]};
  assign LEDG = {unlocked, 5'b0, (st == 3'd3), tries};

  hex7seg h0 (.hex(SW[3:0]),     .seg(HEX0));
  hex7seg h2 (.hex({2'b0, idx}), .seg(HEX2));
  hex7seg h4 (.hex({2'b0, tries}), .seg(HEX4));
  hex7seg h6 (.hex({1'b0, st}),  .seg(HEX6));

  assign HEX1 = 7'h7F;
  assign HEX3 = 7'h7F;
  assign HEX5 = 7'h7F;
  assign HEX7 = 7'h7F;
endmodule
