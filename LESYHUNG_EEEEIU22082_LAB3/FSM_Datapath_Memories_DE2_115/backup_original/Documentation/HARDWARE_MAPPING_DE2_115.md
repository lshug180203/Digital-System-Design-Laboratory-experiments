# DE2-115 Hardware Mapping — Lab 3

| Port | Width | Board resource | Logic convention |
|---|---:|---|---|
| CLOCK_50 | 1 | 50 MHz oscillator | single clock used by the designs |
| KEY[3:0] | 4 | Push-buttons | active low; KEY3 is reset |
| SW[17:0] | 18 | Slide switches | 1 when switch is up |
| LEDR[17:0] | 18 | Red LEDs | 1 = on |
| LEDG[8:0] | 9 | Green LEDs | 1 = on |
| HEX0–HEX7 | 7 each | 7-segment display | active low; bit 0 = segment a, bit 6 = segment g |

The QSF files carry physical pin locations. I/O standards for KEY, SW and HEX depend on DE2-115 jumper bank voltages; check JP6/JP7 and the actual board before final compilation/programming.
