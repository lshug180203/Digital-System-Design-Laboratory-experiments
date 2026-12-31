# WF04 — Gated D Latch vs. Async/Sync DFFs & Enabled Register (`tb_storage`)
- **Testbench / WLF:** `tb_storage.wlf` (Experiment 3)
- **Screenshot:** `../screenshots/WF04_storage_latch_vs_ff.png`
- **Verification Proof:** Directly reproduces Manual Figure 4: `q_latch` follows `d` immediately while `g=1` (`20 ns`) and holds when `g=0`; `q_async`, `q_sync`, and `q_reg` (`0xA5`) load only on `posedge clk` (`43 ns`); asserting `rst_n=0` mid-cycle (`51 ns`) clears `q_async` and `q_reg` immediately while `q_sync` remains `1` until `posedge clk` at `60 ns`.
