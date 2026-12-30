// top_de2_115: Lab 13 top level for the Terasic DE2-115 (Cyclone IV E, EP4CE115F29C7, 50 MHz)
//   Reuses board-independent cpu_board.v unmodified.
//
// Controls (active-low push buttons KEY, slide switches SW):
//   KEY[0]    = reset (active low; pressed = 0 -> cpu_board btn_reset = 1)
//   KEY[1]    = single-step clock (active low; pressed = 0 -> cpu_board btn_step = 1)
//   KEY[3:2]  = reserved (unused)
//   SW[4:0]   = addr (register index for sel=011, word address for sel=100)
//   SW[7:5]   = sel  (000 PCF, 001 InstrD, 010 ALUOutM, 011 R[addr],
//                     100 Mem[addr*4], 101 cycles, 110 DataAdrM, 111 WriteDataM)
//   SW[16:8]  = reserved (unused)
//   SW[17]    = run  (0 = single-step via KEY[1], 1 = auto clock ~2.98 Hz at 50 MHz)
//
// Displays (common-anode 7-segment, active low):
//   HEX7..HEX0 = full 32-bit value[31:0] simultaneously (no half-word switch needed)
//
// Status LEDs (active high):
//   LEDR[0]     = StallD
//   LEDR[1]     = FlushE
//   LEDR[2]     = FlushD
//   LEDR[4:3]   = ForwardAE
//   LEDR[6:5]   = ForwardBE
//   LEDR[7]     = ForwardAD | ForwardBD
//   LEDR[8]     = MemWriteM
//   LEDR[12:9]  = 4'b0000
//   LEDR[15:13] = SW[7:5] (sel echo)
//   LEDR[16]    = cpu_clk indicator
//   LEDR[17]    = SW[17] (run mode indicator)
//
//   LEDG[4:0]   = SW[4:0] (addr echo)
//   LEDG[5]     = ~KEY[1] (STEP pressed)
//   LEDG[6]     = ~KEY[0] (RESET pressed)
//   LEDG[7]     = cpu_clk heartbeat
//   LEDG[8]     = done (set when Mem[84] == 7)
module top_de2_115 #(parameter DIV = 23,
                     parameter DB = 19,
                     parameter MEMFILE = "mipstest.hex")
                   (input         CLOCK_50,
                    input  [3:0]  KEY,
                    input  [17:0] SW,
                    output [17:0] LEDR,
                    output [8:0]  LEDG,
                    output [6:0]  HEX0, HEX1, HEX2, HEX3,
                    output [6:0]  HEX4, HEX5, HEX6, HEX7);
  wire [31:0] value;
  wire [7:0]  hz;
  wire        mw, done, cclk;

  // At 50 MHz: DIV=23 -> 50e6 / 2^24 = 2.980 Hz; DB=19 -> 2^19 / 50e6 = 10.486 ms debounce
  cpu_board #(.DIV(DIV), .DB(DB), .MEMFILE(MEMFILE)) board (
    .clk          (CLOCK_50),
    .btn_reset    (~KEY[0]),
    .btn_step     (~KEY[1]),
    .run          (SW[17]),
    .sel          (SW[7:5]),
    .addr         (SW[4:0]),
    .value        (value),
    .hz           (hz),
    .memwrite_led (mw),
    .done_led     (done),
    .cpu_clk_led  (cclk)
  );

  // Full 32-bit hexadecimal display across HEX7..HEX0 (active-low common anode)
  hex7seg h0 (value[3:0],   HEX0);
  hex7seg h1 (value[7:4],   HEX1);
  hex7seg h2 (value[11:8],  HEX2);
  hex7seg h3 (value[15:12], HEX3);
  hex7seg h4 (value[19:16], HEX4);
  hex7seg h5 (value[23:20], HEX5);
  hex7seg h6 (value[27:24], HEX6);
  hex7seg h7 (value[31:28], HEX7);

  // Red LEDs: mode, clock echo, sel echo, MemWrite, and hazard signals
  assign LEDR = {SW[17], cclk, SW[7:5], 4'b0000, mw, hz};

  // Green LEDs: done flag, clock heartbeat, button feedback, and addr echo
  assign LEDG = {done, cclk, ~KEY[0], ~KEY[1], SW[4:0]};
endmodule
