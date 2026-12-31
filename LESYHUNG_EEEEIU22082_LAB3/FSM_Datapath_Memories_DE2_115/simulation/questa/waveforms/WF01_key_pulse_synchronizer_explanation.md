# WF01 — 2-FF Synchronizer & Falling-Edge Detector (`key_pulse`)
- **Testbench / WLF:** `tb_key_pulse.wlf` (Experiment 1)
- **Screenshot:** `../screenshots/WF01_key_pulse_synchronizer.png`
- **Verification Proof:** Reproduces Manual Figure 3: an asynchronous mid-cycle press (`key_n=0` at `38 ns`) propagates through `s1` (`50 ns`) and `s2` (`70 ns`), generating a **strictly 1-clock-wide** `pulse = s3 & ~s2` (`70–90 ns`) regardless of how many cycles the button remains held (`pressed=1`), followed by a second clean 1-clock pulse at `395 ns`.
