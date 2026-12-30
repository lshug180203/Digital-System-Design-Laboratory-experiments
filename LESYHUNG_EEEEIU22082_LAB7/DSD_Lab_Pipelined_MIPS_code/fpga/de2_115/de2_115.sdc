# de2_115.sdc - Timing constraints for Terasic DE2-115 (EP4CE115F29C7)
# 50 MHz on-board crystal oscillator (PIN_Y2)
create_clock -name CLOCK_50 -period 20.000 [get_ports {CLOCK_50}]
derive_clock_uncertainty

# Asynchronous board inputs (push buttons and slide switches)
set_false_path -from [get_ports {KEY[*] SW[*]}]

# Human-visible outputs (LEDs and seven-segment displays)
set_false_path -to [get_ports {LEDR[*] LEDG[*] HEX0[*] HEX1[*] HEX2[*] HEX3[*] HEX4[*] HEX5[*] HEX6[*] HEX7[*]}]
