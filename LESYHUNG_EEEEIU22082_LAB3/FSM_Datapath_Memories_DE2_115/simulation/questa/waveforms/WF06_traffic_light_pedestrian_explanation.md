# WF06 — Traffic-Light Pedestrian Request Shortening (`tl_fsm`)
- **Testbench / WLF:** `tb_tl_unit.wlf` (Experiment 3, zoomed `900–1360 ns`)
- **Screenshot:** `../screenshots/WF06_traffic_light_pedestrian.png`
- **Verification Proof:** Pressing `ped=1` during `NS_G` while `t=7 > 2` (`945 ns`) sets `req=1`; on the next `tick`, `load=1` reloads `t <= 2` (`T_SHORT`, `985 ns`), and `req` clears automatically to `0` upon transitioning into `NS_Y` (`1065 ns`).
