# Quartus Guide

Each experiment has an independent Quartus directory and QPF. Open the QPF, check the Top-Level Entity shown in the START_HERE.txt, run **Processing → Start Compilation**, then review warnings and Flow Summary. For Ex2 mixed-language, use `Quartus_VHDL_Moore/lab3_ex2_vhd.qpf` and a Quartus edition supporting mixed Verilog/VHDL.

Before programming, review TimeQuest Fmax and verify the DE2-115 JP6/JP7 bank-voltage configuration for KEY/SW/HEX. Select USB-Blaster, JTAG, and the generated `.sof`; make sure the board RUN/PROG switch is set to RUN.
