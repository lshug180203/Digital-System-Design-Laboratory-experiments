// mips_monitor: protocol checker (assertions) + FSM coverage for the multicycle MIPS
//   connected to internal signals of the DUT; it never drives anything
//   Lab 12 extension: monitors BNE (state S12, bne control signal) + 13 states / 19 transitions
module mips_monitor (input        clk, reset,
                     input [3:0]  state,
                     input [31:0] pc, instr,
                     input        pcen, irwrite, regwrite, memwrite, branch, bne);
  integer errors = 0, i, j;
  integer visits [0:15];                     // how often each state was visited
  integer trans  [0:15][0:15];               // how often each transition was taken
  reg [3:0]  prev_state;
  reg [31:0] prev_pc, prev_instr;
  reg        prev_pcen, prev_irwrite, started = 0;
  initial for (i = 0; i < 16; i = i + 1) begin
    visits[i] = 0; for (j = 0; j < 16; j = j + 1) trans[i][j] = 0;
  end
  task fail(input [8*40-1:0] msg);
    begin $display("ASSERTION FAILED at %0t: %0s (state S%0d)", $time, msg, state); errors = errors + 1; end
  endtask
  always @(negedge clk) if (!reset) begin
    // A1..A6: control signals only in the right states
    if (^state === 1'bx)                                   fail("state is x");
    if (memwrite && state != 5)                            fail("MemWrite outside S5");
    if (regwrite && state != 4 && state != 7 && state != 10) fail("RegWrite outside S4/S7/S10");
    if (irwrite && state != 0)                             fail("IRWrite outside S0");
    if (branch && state != 8)                              fail("Branch outside S8");
    if (bne && state != 12)                                fail("BNE outside S12");
    if (branch && bne)                                     fail("Branch and BNE simultaneous");
    // A7, A8: registers with enable must HOLD when the enable was 0
    if (started && !prev_irwrite && instr !== prev_instr)  fail("IR changed without IRWrite");
    if (started && !prev_pcen && pc !== prev_pc)           fail("PC changed without PCEn");
    // coverage
    visits[state] = visits[state] + 1;
    if (started) trans[prev_state][state] = trans[prev_state][state] + 1;
    prev_state = state; prev_pc = pc; prev_instr = instr;
    prev_pcen = pcen; prev_irwrite = irwrite; started = 1;
  end
  task report;                                             // FSM coverage report
    integer ns, nt, ns_base, nt_base;
    begin
      ns = 0; nt = 0; ns_base = 0; nt_base = 0;
      $display("FSM coverage: state visits S0..S12:");
      for (i = 0; i < 13; i = i + 1) begin
        $write(" S%0d:%0d", i, visits[i]);
        if (visits[i] > 0) begin
          ns = ns + 1;
          if (i < 12) ns_base = ns_base + 1;
        end
      end
      $display("");
      for (i = 0; i < 13; i = i + 1) for (j = 0; j < 13; j = j + 1) if (trans[i][j] > 0) begin
        nt = nt + 1;
        if (i < 12 && j < 12) nt_base = nt_base + 1;
      end
      $display("baseline states covered %0d/12, transitions covered %0d/17", ns_base, nt_base);
      $display("extended states covered %0d/13, transitions covered %0d/19", ns, nt);
    end
  endtask
endmodule
