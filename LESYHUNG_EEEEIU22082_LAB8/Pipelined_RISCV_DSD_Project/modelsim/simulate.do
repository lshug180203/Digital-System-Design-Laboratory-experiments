# simulate.do - Launch interactive or batch simulation of complete processor on riscvtest
if {![file exists src/top.v] && [file exists ../src/top.v]} {
    cd ..
}
if {![file exists modelsim/work]} {
    do modelsim/compile.do
}
vsim -voptargs="+acc" +dir=sim/riscvtest +trace work.tb_top
if {![batch_mode]} {
    do modelsim/wave.do
}
run -all
if {![batch_mode]} {
    wave zoom full
}
