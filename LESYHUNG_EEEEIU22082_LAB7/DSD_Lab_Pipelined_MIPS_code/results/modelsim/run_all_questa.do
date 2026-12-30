# =============================================================================
# run_all_questa.do - Chay lan luot 13 mo phong Lab 7 trong Questa 2024.3 GUI
# Cach dung trong cua so Transcript cua Questa:
#   cd c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code
#   do results/modelsim/run_all_questa.do
#
# Luu y: Moi testbench co lenh $finish -> khi Questa hoi "Are you sure you want
# to finish?", bam NO de tiep tuc xem waveform va khong dong phan mem!
# De xem nhanh lai bat ky waveform nao da luu .wlf:
#   vsim -view results/modelsim/wlf/sim_lab11_mipstest.wlf
# =============================================================================

set ROOT "c:/Users/ADMIN/Documents/DSD_backup/lab7/DSD_Lab_Pipelined_MIPS_code"
cd $ROOT
file mkdir "$ROOT/results/modelsim/wlf"
file mkdir "$ROOT/results/modelsim/sim_logs"

set RUNS {
  {lab01_pipeline_regs_tb_flops      tb_flops         ""                               sim_lab01_flops}
  {lab03_alu_regfile_tb_alu          tb_alu           ""                               sim_lab03_alu}
  {lab03_alu_regfile_tb_regfile      tb_regfile       ""                               sim_lab03_regfile}
  {lab05_fetch_tb_lab05_fetch        tb_lab05_fetch   ""                               sim_lab05_fetch}
  {lab06_decode_tb_lab06_decode      tb_lab06_decode  ""                               sim_lab06_decode}
  {lab07_execute_tb_lab07_execute    tb_lab07_execute ""                               sim_lab07_execute}
  {lab08_memwb_tb_lab                tb_lab           "+dir=sim/nohazard +trace"       sim_lab08_nohazard}
  {lab09_forwarding_tb_lab           tb_lab           "+dir=sim/forward +trace"        sim_lab09_forward}
  {lab10_loaduse_stall_tb_lab        tb_lab           "+dir=sim/loaduse +trace"        sim_lab10_loaduse}
  {lab11_branch_jump_tb_lab          tb_lab           "+dir=sim/t3_branch +trace"      sim_lab11_branch}
  {lab11_branch_jump_tb_hazard       tb_hazard        ""                               sim_lab11_hazard}
  {lab11_complete_mips_tb_lab        tb_lab           "+dir=sim/mipstest +trace"       sim_lab11_mipstest}
  {lab13_de2_115_board_tb_top_de2_115 tb_top_de2_115  ""                               sim_lab13_de2_115}
}

puts "=== Da san sang chay 13 bai Lab 7 tren Questa Intel Starter FPGA Edition 2024.3 ==="
puts "De chay TUNG bai va xem waveform, copy tung lenh duoi day vao Transcript:"
puts "  do results/modelsim/waveforms/lab01_pipeline_regs/sim_lab01_flops.do"
puts "  do results/modelsim/waveforms/lab03_alu_regfile/sim_lab03_alu.do"
puts "  do results/modelsim/waveforms/lab03_alu_regfile/sim_lab03_regfile.do"
puts "  do results/modelsim/waveforms/lab05_fetch/sim_lab05_fetch.do"
puts "  do results/modelsim/waveforms/lab06_decode/sim_lab06_decode.do"
puts "  do results/modelsim/waveforms/lab07_execute/sim_lab07_execute.do"
puts "  do results/modelsim/waveforms/lab08_memwb/sim_lab08_nohazard.do"
puts "  do results/modelsim/waveforms/lab09_forwarding/sim_lab09_forward.do"
puts "  do results/modelsim/waveforms/lab10_loaduse_stall/sim_lab10_loaduse.do"
puts "  do results/modelsim/waveforms/lab11_branch_jump/sim_lab11_branch.do"
puts "  do results/modelsim/waveforms/lab11_branch_jump/sim_lab11_hazard.do"
puts "  do results/modelsim/waveforms/lab11_complete_mips/sim_lab11_mipstest.do"
puts "  do results/modelsim/waveforms/lab13_de2_115_board/sim_lab13_de2_115.do"
