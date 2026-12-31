# WF04 — Mixed-Language Verilog + VHDL `"1011"` Sequence Detector (`lab3_ex2_vhd_top`)
- **Testbench / WLF:** `tb_lab3_ex2_vhd.wlf` (Experiment 2 Mixed-Language)
- **Screenshot:** `../screenshots/WF04_vhdl_moore_and_mixed_ex2.png`
- **Verification Proof:** Co-simulates Verilog `lab3_ex2_vhd_top` instantiating VHDL enumerated-state `seq1011_moore_vhd` alongside Verilog `seq1011_mealy`: produces all 3 overlapping detections (`795, 1335, 2055 ns`) and final `history = 10111011`.
