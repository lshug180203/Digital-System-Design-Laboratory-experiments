# Timing constraints for Terasic DE2-115 (Cyclone IV E EP4CE115F29C7)
# Primary 50 MHz board oscillator on PIN_Y2
create_clock -name CLOCK_50 -period 20.000 [get_ports {CLOCK_50}]

# Constrain the generated slow/step CPU clock net (25 MHz / 40 ns timing target;
# actual hardware operates at ~2.98 Hz auto-run or manual push-button single-step).
# This enables Quartus Timing Analyzer to compute the real Fmax and critical path
# of the 5-stage pipelined RISC-V core.
create_clock -name cpu_clk -period 40.000 [get_pins {board|cpu_clk|combout}]

# The board oscillator domain (debouncers/divider) and the slow/manual cpu_clk domain
# only interact through the debounced reset/clock mux and static display mux.
set_clock_groups -asynchronous -group {CLOCK_50} -group {cpu_clk}

derive_clock_uncertainty

# Asynchronous mechanical inputs (switches, push buttons) and static human-visible outputs (LEDs, HEX)
set_false_path -from [get_ports {KEY[*] SW[*]}]
set_false_path -to   [get_ports {LEDR[*] LEDG[*] HEX0[*] HEX1[*] HEX2[*] HEX3[*] HEX4[*] HEX5[*] HEX6[*] HEX7[*]}]
