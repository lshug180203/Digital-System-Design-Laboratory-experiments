# de2_115.sdc - Terasic DE2-115 50 MHz System Clock Constraint (20.000 ns period)
create_clock -name CLOCK_50 -period 20.000 [get_ports {CLOCK_50}]
derive_clock_uncertainty
