@echo off
setlocal EnableExtensions EnableDelayedExpansion
set "ROOT=%~dp0.."
for %%E in (Experiment1_7Segment Experiment2_ALU Experiment3_Storage Experiment4_Stopwatch Experiment5_Shift_LFSR) do (
  echo ==== %%E ====
  pushd "%ROOT%\EDA_Playground\%%E" || exit /b 1
  set "TB="
  if "%%E"=="Experiment1_7Segment" set "TB=tb_lab2_ex1"
  if "%%E"=="Experiment2_ALU" set "TB=tb_lab2_ex2"
  if "%%E"=="Experiment3_Storage" set "TB=tb_lab2_ex3"
  if "%%E"=="Experiment4_Stopwatch" set "TB=tb_lab2_ex4"
  if "%%E"=="Experiment5_Shift_LFSR" set "TB=tb_lab2_ex5"
  if not defined TB (
    echo ERROR: no testbench configured for %%E
    popd
    exit /b 1
  )
  iverilog -g2005 -s !TB! -o sim.out design.v testbench.v
  if errorlevel 1 (
    popd
    exit /b 1
  )
  vvp sim.out
  if errorlevel 1 (
    popd
    exit /b 1
  )
  popd
)
echo Simulation batch finished. Experiment 6 mixed language is run with a mixed-language simulator or its VHDL-only test.
endlocal
