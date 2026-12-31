`timescale 1ns/1ps
// pwm8: 8-bit single-clock Pulse-Width Modulation (PWM) LED brightness controller
//   Lab 2 Section III Bonus Exercise 5 (PWM LED Dimmer: LED on while cnt < duty)
module pwm8 (input       clk,
             input       rst_n,
             input [7:0] duty,
             output      pwm_out);
  reg [7:0] cnt;

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) cnt <= 8'd0;
    else        cnt <= cnt + 8'd1;
  end

  assign pwm_out = (cnt < duty);
endmodule
