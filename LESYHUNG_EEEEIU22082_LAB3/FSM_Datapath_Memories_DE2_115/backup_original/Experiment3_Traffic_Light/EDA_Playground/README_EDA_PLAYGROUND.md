# Traffic-Light Controller: FSM + Timer Datapath

1. Open EDA Playground.
2. Select **Icarus Verilog**.
3. Paste `design.v` into Design and `testbench.v` into Testbench.
4. Enable **Open EPWave after run**.
5. Click Run. The testbench prints PASS/FAIL and writes `dump.vcd`.

Waveform signals to inspect: `CLOCK_50`, `KEY`, `SW`, module state/counter signals under `dut`, `LEDR`, `LEDG`, and `HEX*`.
