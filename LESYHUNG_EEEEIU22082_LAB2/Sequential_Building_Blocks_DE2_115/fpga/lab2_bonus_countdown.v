`timescale 1ns/1ps
// lab2_bonus_countdown: Lab 2 Section III Bonus Extension (MM:SS Countdown Timer + PWM Dimmer)
//   KEY[1] (press) = load MM:SS from SW[15:0]; SW[0] = run countdown; KEY[0] = clear; KEY[3] = rst_n
//   SW[17] = x100 fast mode; SW[16] = PWM LED dimmer mode using SW[8:1] duty when not in alarm
//   At 00:00 after starting, alarm latches and flashes all LEDR[17:0] (PWM-modulated) + LEDG[8]
module lab2_bonus_countdown #(parameter integer CLK_HZ     = 50_000_000,
                              parameter [15:0]  STUDENT_ID = 16'h2082)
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
  wire       clr   = ~KEY[0];
  wire       load  = ~KEY[1];
  wire       run   = SW[0];
  wire       tick_1hz, tick_100hz, tick_flash, tick;
  wire [3:0] s0, s1, m0, m1;
  /* verilator lint_off UNUSEDSIGNAL */
  wire       b0, b1, b2, b3;
  /* verilator lint_on UNUSEDSIGNAL */
  wire       is_zero = (s0 == 4'd0) && (s1 == 4'd0) && (m0 == 4'd0) && (m1 == 4'd0);
  wire       step_en;
  wire       pwm_sig;
  reg        armed, alarm, flash;

  tick_gen #(.N(CLK_HZ))       t1 (.clk(clk), .rst_n(rst_n), .tick(tick_1hz));
  tick_gen #(.N(CLK_HZ / 100)) t2 (.clk(clk), .rst_n(rst_n), .tick(tick_100hz));
  tick_gen #(.N(CLK_HZ / 4))   tf (.clk(clk), .rst_n(rst_n), .tick(tick_flash));
  assign tick    = SW[17] ? tick_100hz : tick_1hz;
  assign step_en = tick && run && !is_zero;

  bcd_down_counter #(.MAX(4'd9)) sec_ones (.clk(clk), .rst_n(rst_n), .clr(clr), .load(load), .din(SW[3:0]),   .en(step_en), .q(s0), .bo(b0));
  bcd_down_counter #(.MAX(4'd5)) sec_tens (.clk(clk), .rst_n(rst_n), .clr(clr), .load(load), .din(SW[7:4]),   .en(b0),      .q(s1), .bo(b1));
  bcd_down_counter #(.MAX(4'd9)) min_ones (.clk(clk), .rst_n(rst_n), .clr(clr), .load(load), .din(SW[11:8]),  .en(b1),      .q(m0), .bo(b2));
  bcd_down_counter #(.MAX(4'd5)) min_tens (.clk(clk), .rst_n(rst_n), .clr(clr), .load(load), .din(SW[15:12]), .en(b2),      .q(m1), .bo(b3));

  // Track armed state and trigger alarm exactly when countdown transitions 00:01 -> 00:00
  wire last_second = (m1 == 4'd0) && (m0 == 4'd0) && (s1 == 4'd0) && (s0 == 4'd1);
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      armed <= 1'b0;
      alarm <= 1'b0;
      flash <= 1'b0;
    end else if (clr) begin
      armed <= 1'b0;
      alarm <= 1'b0;
      flash <= 1'b0;
    end else if (load) begin
      armed <= (SW[15:0] != 16'h0000);
      alarm <= 1'b0;
      flash <= 1'b1;
    end else begin
      if (step_en && last_second && armed) begin
        alarm <= 1'b1;
        flash <= 1'b1;
      end
      if (alarm && tick_flash)
        flash <= ~flash;
    end
  end

  // 8-bit PWM dimmer (duty = SW[8:1] in dimmer mode SW[16]=1, else full brightness 8'hFF)
  wire [7:0] duty = SW[16] ? SW[8:1] : 8'hFF;
  pwm8 u_pwm (.clk(clk), .rst_n(rst_n), .duty(duty), .pwm_out(pwm_sig));

  assign LEDR = alarm   ? {18{flash & pwm_sig}} :
                SW[16]  ? {18{pwm_sig}}         : {17'b0, run};
  assign LEDG = {alarm, 6'b0, armed, step_en};

  hex7seg h0 (.hex(s0),                .seg(HEX0));
  hex7seg h1 (.hex(s1),                .seg(HEX1));
  hex7seg h2 (.hex(m0),                .seg(HEX2));
  hex7seg h3 (.hex(m1),                .seg(HEX3));
  hex7seg h4 (.hex(STUDENT_ID[3:0]),   .seg(HEX4));
  hex7seg h5 (.hex(STUDENT_ID[7:4]),   .seg(HEX5));
  hex7seg h6 (.hex(STUDENT_ID[11:8]),  .seg(HEX6));
  hex7seg h7 (.hex(STUDENT_ID[15:12]), .seg(HEX7));
endmodule
