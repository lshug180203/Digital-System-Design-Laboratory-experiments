# DE2-115 Physical Hardware Testing Status (Lab 2)

- **Hardware Probe Performed:** `jtagconfig.exe` and `quartus_pgm.exe -l` executed via `quartus_program(action="detect")`.
- **Actual Result:** `No JTAG hardware available` (`jtagconfig` return code `4`, `usb_blaster_detected: false`).
- **Physical Board Testing Status:** **NOT PERFORMED** (no physical Terasic DE2-115 / USB-Blaster attached to this workstation).
- **Verified Hardware Readiness:**
  1. All 7 DE2-115 top-level designs (`lab2_ex1`..`lab2_ex6` and `lab2_bonus_countdown`) compiled cleanly in **Intel Quartus Prime Lite 24.1std.0 Build 1077** for `EP4CE115F29C7` with `0` errors, generating 7 `.sof` bitstreams in `quartus/bitstreams/`.
  2. All 106 DE2-115 pin locations and bank I/O standards in `quartus/lab2_de2_115.qsf` were generated directly from the official Terasic `DE2_115_pin_assignments.csv` (`0` conflicts, `0` missing pins).
  3. Default `STUDENT_ID` parameter is configured to `16'h2082` (`LÊ SỸ HƯNG — EEEEIU22082`) so `HEX7..HEX4` automatically display `2082` upon programming.
  4. Complete step-by-step DE2-115 bench verification tables for Checkpoints `CP1`–`CP6` + Bonus are documented in `documentation/hardware_test_procedure.md`.
