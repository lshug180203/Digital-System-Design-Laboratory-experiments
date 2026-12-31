# WF10 — Bonus Extension: MM:SS Countdown Timer with Alarm & PWM Dimmer (`lab2_bonus_countdown`)
- **Testbench / WLF:** `tb_lab2_bonus.wlf` (Section III Bonus Extension)
- **Screenshot:** `../screenshots/WF10_bonus_countdown_pwm.png`
- **Verification Proof:** Loads preset `01:02` (`2585 ns`), borrows cleanly across minute boundary `01:00 -> 00:59` (`b0=b1=1` at `2875 ns`, wrapping at `2885 ns`), counts down to `00:00` where `alarm=1` latches (`8785 ns`) lighting `LEDR=3FFFF`, and flashes `LEDR` (`3FFFF -> 00000` at `10,085 ns`) until cleared.
