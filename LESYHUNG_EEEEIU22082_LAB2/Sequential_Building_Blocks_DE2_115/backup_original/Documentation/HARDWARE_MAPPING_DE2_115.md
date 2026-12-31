# DE2-115 hardware mapping used by this Lab 2 project

| Port | Width | Board resource | Polarity / meaning |
|---|---:|---|---|
| CLOCK_50 | 1 | 50 MHz oscillator | only clock source in the manual |
| KEY[3:0] | 4 | push-buttons | active low: 0 when pressed |
| SW[17:0] | 18 | slide switches | 1 when switch is up |
| LEDR[17:0] | 18 | red LEDs | active high |
| LEDG[8:0] | 9 | green LEDs | active high |
| HEX0..HEX7 | 7 each | seven-segment displays | active low; bit 0=a, bit 6=g |

The signal names and port widths are taken from the uploaded manual pp. 4–5. The pin locations are taken from the Terasic DE2-115 User Manual: switch/button tables 4-1/4-2, LED tables 4-3, seven-segment table 4-4, and clock table 4-5. The pin CSV is included in `Documentation/DE2_115_pin_assignments.csv`.

I/O standard caveat: the Terasic manual labels KEY/SW and several HEX banks as dependent on jumper settings JP6/JP7. The QSF therefore sets the pin locations but does not force those bank I/O standards. Confirm your actual jumpers and board revision before programming.
