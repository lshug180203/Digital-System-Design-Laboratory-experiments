# WF06a — Main Controller Moore FSM (`maindec`)
- **Testbench / WLF:** `tb_maindec.wlf` (Labs 9 & 12)
- **Screenshot:** `../screenshots/WF06a_controller_fsm.png`
- **Signals Shown:** `clk`, `reset`, `op`, `state`, `nextstate`, and all 16 Moore control outputs (`pcwrite` through `aluop`, including `bne`).
- **Verification Proof:**
  - Covers all 7 instruction paths: `lw` (`S0-S1-S2-S3-S4`, cursor `60 ns`), `sw` (`S0-S1-S2-S5`), R-type (`S0-S1-S6-S7`), `beq` (`S0-S1-S8`, cursor `170 ns`, `branch=1`), `addi` (`S0-S1-S9-S10`), `j` (`S0-S1-S11`, `pcsrc=10`), and Lab 12 `bne` (`S0-S1-S12`, active cursor `270 ns`, `state=12, bne=1, alusrca=1, pcsrc=01, aluop=01`).
