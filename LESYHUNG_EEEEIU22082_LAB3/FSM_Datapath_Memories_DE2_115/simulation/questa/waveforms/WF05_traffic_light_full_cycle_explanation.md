# WF05 — Traffic-Light Controller + Timer Datapath Full 22-Tick Cycle (`tl_fsm`, `tl_timer`)
- **Testbench / WLF:** `tb_tl_unit.wlf` (Experiment 3, `0–920 ns`)
- **Screenshot:** `../screenshots/WF05_traffic_light_full_cycle.png`
- **Verification Proof:** Reproduces Manual Figure 9: `state` steps through all 6 phases `NS_G (8 ticks) -> NS_Y (2) -> ALL_R1 (1) -> EW_G (8) -> EW_Y (2) -> ALL_R2 (1) -> NS_G` (`22` ticks total), loading `dur(nx)` whenever `tick & last` asserts and maintaining strict mutual exclusion between `ns` and `ew`.
