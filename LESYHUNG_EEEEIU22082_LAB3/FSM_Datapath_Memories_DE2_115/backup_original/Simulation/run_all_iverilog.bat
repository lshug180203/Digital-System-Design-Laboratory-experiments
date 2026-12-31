@echo off
setlocal
set ROOT=%~dp0..
set OUT=%~dp0out
if not exist "%OUT%" mkdir "%OUT%"
call :run Experiment1_Synchronizer tb_lab3_ex1 || exit /b 1
call :run Experiment2_Sequence_Detector tb_lab3_ex2 || exit /b 1
call :run Experiment3_Traffic_Light tb_lab3_ex3 || exit /b 1
call :run Experiment4_ROM_Scroller tb_lab3_ex4 || exit /b 1
call :run Experiment5_RAM_Recorder tb_lab3_ex5 || exit /b 1
echo All Icarus tests completed.
exit /b 0
:run
set EXP=%1
set TOP=%2
echo ===== %EXP% =====
iverilog -g2005 -s %TOP% -o "%OUT%\%TOP%.vvp" "%ROOT%\%EXP%\EDA_Playground\design.v" "%ROOT%\%EXP%\EDA_Playground\testbench.v"
if errorlevel 1 exit /b 1
pushd "%OUT%"
vvp "%TOP%.vvp"
if errorlevel 1 (popd & exit /b 1)
popd
exit /b 0
