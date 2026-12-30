# ==============================================================================
# quartus/create_project.tcl
# Reproducible Quartus Prime Tcl script for Experiment 5 (Base Single-Cycle MIPS)
#
# Target Board : Terasic DE2-115 (Cyclone IV E, EP4CE115F29C7)
# Top Entity   : lab8_top
# Run from quartus/ folder:
#   quartus_sh -t create_project.tcl
# ==============================================================================

package require ::quartus::project

set PROJ_NAME "lab8"
set TOP_NAME  "lab8_top"
if {[file exists "./DE2_115_pin_assignments.csv"]} {
    set PIN_CSV [file normalize "./DE2_115_pin_assignments.csv"]
} else {
    set PIN_CSV [file normalize "../../../DE2_115_pin_assignments.csv"]
    if {[file exists $PIN_CSV]} {
        file copy -force $PIN_CSV "./DE2_115_pin_assignments.csv"
    }
}

if {![file exists $PIN_CSV]} {
    error "Official pin CSV not found at: $PIN_CSV"
}

# Copy 64-word padded ROM initialization files from lab8/prog/ into quartus/
file copy -force "../lab8/prog/memfile.dat" "./memfile.dat"
file copy -force "../lab8/prog/fib.dat"     "./fib.dat"

project_new $PROJ_NAME -revision $PROJ_NAME -overwrite

set_global_assignment -name FAMILY "Cyclone IV E"
set_global_assignment -name DEVICE EP4CE115F29C7
set_global_assignment -name TOP_LEVEL_ENTITY $TOP_NAME
set_global_assignment -name PROJECT_OUTPUT_DIRECTORY output_files
set_global_assignment -name MIN_CORE_JUNCTION_TEMP 0
set_global_assignment -name MAX_CORE_JUNCTION_TEMP 85
set_global_assignment -name ERROR_CHECK_FREQUENCY_DIVISOR 1
set_global_assignment -name NOMINAL_CORE_SUPPLY_VOLTAGE 1.2V
set_global_assignment -name POWER_PRESET_COOLING_SOLUTION "23 MM HEAT SINK WITH 200 LFPM AIRFLOW"
set_global_assignment -name POWER_BOARD_THERMAL_MODEL "NONE (CONSERVATIVE)"

# TimeQuest SDC constraint (CLOCK_50 = 50 MHz / 20.000 ns)
set_global_assignment -name SDC_FILE ../lab8/board/lab8.sdc

# All of lab8/rtl/ EXCEPT top.v, fetch.v, and flopr.v (per Section 7 / Manual Section II.5.5)
foreach rtl_file {
    mux2.v
    adder.v
    sl2.v
    signext.v
    flopenr.v
    regfile.v
    alu.v
    aludec.v
    maindec.v
    controller.v
    datapath.v
    mips.v
    imem.v
    dmem.v
} {
    set_global_assignment -name VERILOG_FILE "../lab8/rtl/$rtl_file"
}

# DE2-115 board helper modules and top-level wrapper
set_global_assignment -name VERILOG_FILE ../lab8/board/lab8_board.v
set_global_assignment -name VERILOG_FILE ../lab8/board/lab8_top.v

# Build exact set of 106 scalar ports on lab8_top
array set WANTED_PORTS {}
set WANTED_PORTS(CLOCK_50) 1
for {set i 0} {$i < 4}  {incr i} { set WANTED_PORTS(KEY\[$i\])  1 }
for {set i 0} {$i < 18} {incr i} { set WANTED_PORTS(SW\[$i\])   1 }
for {set i 0} {$i < 18} {incr i} { set WANTED_PORTS(LEDR\[$i\]) 1 }
for {set i 0} {$i < 9}  {incr i} { set WANTED_PORTS(LEDG\[$i\]) 1 }
for {set h 0} {$h < 8}  {incr h} {
    for {set s 0} {$s < 7} {incr s} {
        set WANTED_PORTS(HEX${h}\[$s\]) 1
    }
}

# Parse official DE2_115_pin_assignments.csv and apply location + IO_STANDARD
set fh [open $PIN_CSV r]
set matched 0
while {[gets $fh line] >= 0} {
    set trimmed [string trim $line]
    if {$trimmed eq "" || [string index $trimmed 0] eq "#"} { continue }
    set cols [split $trimmed ","]
    if {[llength $cols] < 6} { continue }
    set sig [string trim [lindex $cols 0]]
    set loc [string trim [lindex $cols 2]]
    set ios [string trim [lindex $cols 5]]
    if {[info exists WANTED_PORTS($sig)] && [string match "PIN_*" $loc]} {
        set_location_assignment $loc -to $sig
        if {$ios ne ""} {
            set_instance_assignment -name IO_STANDARD $ios -to $sig
        }
        unset WANTED_PORTS($sig)
        incr matched
    }
}
close $fh

if {[array size WANTED_PORTS] > 0} {
    error "Unmatched lab8_top ports in CSV: [lsort [array names WANTED_PORTS]]"
}

export_assignments
project_close
post_message "Created project '$PROJ_NAME' (top=$TOP_NAME, device=EP4CE115F29C7) with $matched verified DE2-115 pin assignments."
