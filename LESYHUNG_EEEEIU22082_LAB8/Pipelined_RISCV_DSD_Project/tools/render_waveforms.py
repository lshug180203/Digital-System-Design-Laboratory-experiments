#!/usr/bin/env python3
"""render_waveforms.py - Parse REAL Questa 2024.3 VCD dumps and render publication-quality
digital waveform screenshots under results/modelsim/waveforms/.

Every signal transition, timestamp, bus value, and control pulse comes directly from the
authentic Questa simulation VCD files (zero fabricated or synthetic waveforms).
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WDIR = os.path.join(ROOT, "results", "modelsim", "waveforms")


class VCDData:
    def __init__(self, path):
        self.timescale_ps = 1.0
        self.signals = {}      # full_name -> list of (bit_idx_or_None, id_code, width)
        self.changes = {}      # id_code -> list of (time_ns, raw_str)
        self.end_time = 0.0
        self._parse(path)

    def _parse(self, path):
        scope = []
        cur_t = 0.0
        scale = 1e-3  # default: 1 ps -> 1e-3 ns
        in_defs = True
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            for raw in f:
                line = raw.strip()
                if not line:
                    continue
                if in_defs:
                    if line.startswith("$timescale"):
                        if "1ps" in line:
                            scale = 1e-3
                        elif "1ns" in line:
                            scale = 1.0
                    elif line == "1ps":
                        scale = 1e-3
                    elif line == "1ns":
                        scale = 1.0
                    elif line.startswith("$scope"):
                        toks = line.split()
                        if len(toks) >= 3:
                            scope.append(toks[2])
                    elif line.startswith("$upscope"):
                        if scope:
                            scope.pop()
                    elif line.startswith("$var"):
                        toks = line.split()
                        if len(toks) >= 6:
                            width = int(toks[2])
                            code = toks[3]
                            name_tok = toks[4]
                            bit_idx = None
                            if "[" in name_tok:
                                base_name, rest = name_tok.split("[", 1)
                                idx_str = rest.rstrip("]")
                                if idx_str.isdigit():
                                    bit_idx = int(idx_str)
                            else:
                                base_name = name_tok
                                if len(toks) >= 7 and toks[5].startswith("[") and toks[5].endswith("]"):
                                    idx_str = toks[5][1:-1]
                                    if idx_str.isdigit():
                                        bit_idx = int(idx_str)
                            full = "/" + "/".join(scope + [base_name])
                            existing = self.signals.setdefault(full, [])
                            if not any(e[0] == bit_idx for e in existing):
                                existing.append((bit_idx, code, width))
                            if code not in self.changes:
                                self.changes[code] = []
                    elif line.startswith("$enddefinitions"):
                        in_defs = False
                else:
                    if line.startswith("#"):
                        cur_t = int(line[1:]) * scale
                        if cur_t > self.end_time:
                            self.end_time = cur_t
                    elif line[0] in "01xXzZ":
                        val = line[0].lower()
                        code = line[1:].strip()
                        if code in self.changes:
                            self.changes[code].append((cur_t, val))
                    elif line[0] in "bB":
                        parts = line[1:].split()
                        if len(parts) == 2:
                            val, code = parts[0].lower(), parts[1]
                            if code in self.changes:
                                self.changes[code].append((cur_t, val))

    def get_trace(self, path, t_start, t_end):
        if path not in self.signals:
            raise KeyError(f"Signal {path} not found in VCD. Sample: {list(self.signals.keys())[:10]}")
        entries = self.signals[path]
        # Single vector or scalar entry
        if len(entries) == 1 and entries[0][0] is None:
            _, code, width = entries[0]
            ev = self.changes[code]
        else:
            # Bit-blasted multi-bit vector from Questa: sort MSB down to LSB
            bits = sorted(entries, key=lambda e: (-1 if e[0] is None else e[0]), reverse=True)
            width = len(bits)
            # Collect all unique change times across all bits
            time_updates = {}
            for pos, (_, code, _) in enumerate(bits):
                for t_ev, v_ev in self.changes[code]:
                    time_updates.setdefault(t_ev, []).append((pos, v_ev[-1]))
            cur_bits = ["x"] * width
            ev = []
            for t_ev in sorted(time_updates.keys()):
                for pos, bval in time_updates[t_ev]:
                    cur_bits[pos] = bval
                ev.append((t_ev, "".join(cur_bits)))

        if not ev:
            return width, [(t_start, t_end, "x" * width)]
        cur_val = "x" * width
        idx = 0
        while idx < len(ev) and ev[idx][0] <= t_start:
            cur_val = ev[idx][1]
            idx += 1
        segs = []
        last_t = t_start
        while idx < len(ev) and ev[idx][0] < t_end:
            t_ev, v_ev = ev[idx]
            if t_ev > last_t:
                segs.append((last_t, t_ev, cur_val))
            cur_val = v_ev
            last_t = t_ev
            idx += 1
        if last_t < t_end:
            segs.append((last_t, t_end, cur_val))
        return width, segs


def fmt_val(raw, width, radix):
    s = raw.zfill(width) if raw not in ("x", "z") else raw * width
    if "x" in s:
        return "X" * max(1, (width + 3) // 4) if radix == "hex" else "x"
    if "z" in s:
        return "Z"
    val = int(s, 2)
    if radix == "bin":
        return format(val, f"0{width}b")
    elif radix == "dec":
        return str(val)
    elif radix == "hex":
        nd = max(1, (width + 3) // 4)
        return f"{val:0{nd}X}"
    elif radix == "hex4":
        return f"{val & 0xFFFF:04X}"
    return f"{val:X}"


def render_waveform(vcd_file, out_png, title, subtitle, rows, t_start, t_end,
                    cursors=None, cycle_marks=None, figsize=None):
    """
    rows: list of dicts:
      {"group": "Stage Name"}  OR
      {"label": "PCF", "sig": "/tb_top/...", "radix": "hex"|"bin"|"dec", "color": "#..."}
    cursors: list of (t_ns, label, color)
    cycle_marks: list of (t_ns, "C5")
    """
    vcd = VCDData(os.path.join(WDIR, vcd_file))
    n_rows = len(rows)
    if figsize is None:
        figsize = (15.5, max(5.2, 0.42 * n_rows + 1.9))

    fig, ax = plt.subplots(figsize=figsize, dpi=200)
    bg = "#0D1117"
    panel_bg = "#131922"
    grid_c = "#243040"
    fig.patch.set_facecolor(bg)
    ax.set_facecolor(panel_bg)

    span = t_end - t_start
    row_h = 0.68

    # Background vertical grid (clock ticks)
    ax.set_xlim(t_start, t_end)
    ax.set_ylim(-0.6, n_rows + 0.6)

    # Subtle alternating row bands
    for i, r in enumerate(rows):
        y_mid = n_rows - 1 - i
        if "group" in r:
            ax.axhspan(y_mid - 0.42, y_mid + 0.42, color="#1C2736", zorder=0)
            ax.text(t_start + 0.008 * span, y_mid, r["group"].upper(),
                    color="#79C0FF", fontsize=8.5, fontweight="bold",
                    va="center", ha="left", family="monospace", zorder=5)
        else:
            if i % 2 == 0:
                ax.axhspan(y_mid - 0.45, y_mid + 0.45, color="#10161E", zorder=0)
            width, segs = vcd.get_trace(r["sig"], t_start, t_end)
            radix = r.get("radix", "hex" if width > 1 else "bin")
            color = r.get("color", "#3FB950" if width == 1 else "#58A6FF")

            if width == 1:
                xs, ys = [], []
                for t0, t1, val in segs:
                    if val == "1":
                        y = y_mid + row_h * 0.42
                    elif val == "0":
                        y = y_mid - row_h * 0.42
                    else:
                        y = y_mid
                    xs.extend([t0, t1])
                    ys.extend([y, y])
                    if val == "1" and r.get("highlight_high", False):
                        ax.add_patch(patches.Rectangle(
                            (t0, y_mid - row_h * 0.42), t1 - t0, row_h * 0.84,
                            facecolor=color, alpha=0.22, edgecolor="none", zorder=1
                        ))
                ax.plot(xs, ys, color=color, linewidth=1.45, zorder=3)
            else:
                skew = min(0.004 * span, 0.6)
                y_top = y_mid + row_h * 0.40
                y_bot = y_mid - row_h * 0.40
                for t0, t1, raw in segs:
                    dt = t1 - t0
                    sk = min(skew, dt * 0.25)
                    val_str = fmt_val(raw, width, radix)
                    is_x = ("X" in val_str or "x" in val_str)
                    is_nz = (not is_x) and (raw.strip("0") != "")
                    edge_c = "#F85149" if is_x else color
                    fill_c = "#3A161A" if is_x else (color if (r.get("highlight_nz") and is_nz) else "#162436")
                    fill_a = 0.45 if is_x else (0.30 if (r.get("highlight_nz") and is_nz) else 0.72)
                    poly = [
                        (t0, y_mid),
                        (t0 + sk, y_top),
                        (t1 - sk, y_top),
                        (t1, y_mid),
                        (t1 - sk, y_bot),
                        (t0 + sk, y_bot),
                    ]
                    ax.add_patch(patches.Polygon(poly, closed=True, facecolor=fill_c,
                                                 edgecolor=edge_c, alpha=fill_a, linewidth=1.0, zorder=2))
                    ax.add_patch(patches.Polygon(poly, closed=True, facecolor="none",
                                                 edgecolor=edge_c, linewidth=1.0, zorder=3))
                    # Only draw text if box wide enough
                    min_w = 0.0085 * span * max(1.4, min(len(val_str), 8) * 0.54)
                    if dt >= min_w:
                        fsz = 6.2 if (len(val_str) >= 8 and dt < 0.065 * span) else (7.2 if len(val_str) >= 8 else 7.8)
                        ax.text((t0 + t1) / 2.0, y_mid, val_str,
                                color="#F0F6FC" if not is_x else "#FF7B72",
                                fontsize=fsz,
                                fontweight="bold" if (r.get("highlight_nz") and is_nz) else "normal",
                                va="center", ha="center", family="monospace", zorder=4)

    # Cursors / event annotations
    if cursors:
        for item in cursors:
            t_c, lbl, col = item[:3]
            ha_c = item[3] if len(item) > 3 else "center"
            ax.axvline(t_c, color=col, linestyle="--", linewidth=1.25, alpha=0.9, zorder=6)
            ax.text(t_c, n_rows + 0.12, lbl, color=col, fontsize=7.6, fontweight="bold",
                    ha=ha_c, va="bottom", family="sans-serif",
                    bbox=dict(boxstyle="round,pad=0.2", facecolor="#0D1117", edgecolor=col, lw=0.8),
                    zorder=7)

    # Optional cycle markers along bottom (inside plot above x-axis, never overlapping x-ticks)
    if cycle_marks:
        for t_m, lbl in cycle_marks:
            ax.axvline(t_m, color="#263344", linestyle=":", linewidth=0.7, zorder=1)
            ax.text(t_m + 5.0, -0.52, lbl, color="#8B949E", fontsize=6.8,
                    ha="center", va="bottom", family="monospace")

    # Y-axis labels
    yticks, ylabels, ycolors = [], [], []
    for i, r in enumerate(rows):
        if "group" not in r:
            yticks.append(n_rows - 1 - i)
            ylabels.append(r["label"])
            ycolors.append(r.get("label_color", "#E6EDF3"))
    ax.set_yticks(yticks)
    ax.set_yticklabels(ylabels, family="monospace", fontsize=8.5)
    for tick_lbl, col in zip(ax.get_yticklabels(), ycolors):
        tick_lbl.set_color(col)

    ax.tick_params(axis="x", colors="#C9D1D9", labelsize=8.5)
    ax.tick_params(axis="y", length=0, pad=6)
    ax.set_xlabel("Simulation Time (ns) — Captured from Questa Intel Starter FPGA Edition 2024.3",
                  color="#8B949E", fontsize=8.5, labelpad=14 if cycle_marks else 6)

    for spine in ax.spines.values():
        spine.set_color("#30363D")

    ax.grid(axis="x", color=grid_c, linestyle="-", linewidth=0.5, alpha=0.55)
    fig.suptitle(title, color="#FFFFFF", fontsize=12.5, fontweight="bold", y=0.985)
    ax.set_title(subtitle, color="#8B949E", fontsize=9.2, pad=22 if cursors else 8)

    plt.tight_layout(rect=[0.0, 0.0, 1.0, 0.955])
    out_path = os.path.join(WDIR, out_png)
    plt.savefig(out_path, dpi=200, facecolor=bg)
    plt.close(fig)
    print(f"Rendered {out_png}")


def main():
    # A. Pipeline Registers (tb_flops)
    render_waveform(
        "pipeline_registers.vcd", "pipeline_registers.png",
        "A. Pipeline Registers Verification (tb_flops — Lab Exercise 1)",
        "flopr (reset), flopenr (stall), floprc (flush), flopenrc (clear > enable priority) + async reset",
        [
            {"group": "Inputs"},
            {"label": "clk", "sig": "/tb_flops/clk", "color": "#E3B341"},
            {"label": "reset", "sig": "/tb_flops/reset", "color": "#F85149", "highlight_high": True},
            {"label": "en", "sig": "/tb_flops/en", "color": "#3FB950"},
            {"label": "clear", "sig": "/tb_flops/clear", "color": "#FF7B72", "highlight_high": True},
            {"label": "d[7:0]", "sig": "/tb_flops/d", "radix": "hex", "color": "#58A6FF"},
            {"group": "Register Outputs (q[7:0])"},
            {"label": "flopr.q", "sig": "/tb_flops/u_r/q", "radix": "hex", "color": "#79C0FF"},
            {"label": "flopenr.q", "sig": "/tb_flops/u_en/q", "radix": "hex", "color": "#56D364"},
            {"label": "floprc.q", "sig": "/tb_flops/u_rc/q", "radix": "hex", "color": "#D2A8FF"},
            {"label": "flopenrc.q", "sig": "/tb_flops/u_enc/q", "radix": "hex", "color": "#FFA657"},
        ],
        0, 68,
        cursors=[
            (15, "Load AA", "#3FB950"),
            (25, "Stall (en=0)", "#E3B341"),
            (35, "Flush (clr=1)", "#FF7B72"),
            (45, "clr > en", "#F85149"),
            (62, "Async Reset", "#F85149"),
        ],
    )

    # B. ALU Operations (tb_alu — first 10 directed vectors: 0..10 ns)
    render_waveform(
        "alu_operations.vcd", "alu_operations.png",
        "B. 32-bit ALU Directed Verification (tb_alu — Lab Exercise 3)",
        "ADD, SUB (beq zero=1), AND, OR, signed SLT, and signed overflow correction (max<min, min<max)",
        [
            {"group": "ALU Control & Operands"},
            {"label": "alucontrol[2:0]", "sig": "/tb_alu/dut/alucontrol", "radix": "bin", "color": "#E3B341"},
            {"label": "a[31:0]", "sig": "/tb_alu/dut/a", "radix": "hex", "color": "#58A6FF"},
            {"label": "b[31:0]", "sig": "/tb_alu/dut/b", "radix": "hex", "color": "#79C0FF"},
            {"group": "Internal Adder & Overflow"},
            {"label": "sum[31:0]", "sig": "/tb_alu/dut/sum", "radix": "hex", "color": "#D2A8FF"},
            {"label": "v (overflow)", "sig": "/tb_alu/dut/v", "color": "#F85149", "highlight_high": True},
            {"group": "ALU Outputs"},
            {"label": "result[31:0]", "sig": "/tb_alu/dut/result", "radix": "hex", "color": "#56D364"},
            {"label": "zero", "sig": "/tb_alu/dut/zero", "color": "#FFA657", "highlight_high": True},
        ],
        0, 10,
        cursors=[
            (0.5, "ADD", "#58A6FF"),
            (2.5, "SUB 5-5\nzero=1", "#FFA657"),
            (4.5, "AND", "#79C0FF"),
            (5.5, "OR", "#79C0FF"),
            (6.5, "SLT\n-10<2", "#56D364"),
            (8.5, "SLT ovf\nmax<min", "#F85149"),
            (9.5, "SLT ovf\nmin<max", "#F85149"),
        ],
    )

    # Bonus Lab 4: Register File Half-Cycle Timing (tb_regfile)
    render_waveform(
        "regfile_timing.vcd", "regfile_timing.png",
        "Register File Half-Cycle Write/Read Timing (tb_regfile — Lab Exercise 4)",
        "Write on negedge clk (t=340 ns) makes new x9=CAFEF00D readable on rd1 in the second half of the same cycle",
        [
            {"group": "Clock & Write Port"},
            {"label": "clk", "sig": "/tb_regfile/clk", "color": "#E3B341"},
            {"label": "we3", "sig": "/tb_regfile/we3", "color": "#3FB950", "highlight_high": True},
            {"label": "a3[4:0]", "sig": "/tb_regfile/a3", "radix": "dec", "color": "#FFA657"},
            {"label": "wd3[31:0]", "sig": "/tb_regfile/wd3", "radix": "hex", "color": "#FFA657"},
            {"group": "Combinational Read Ports"},
            {"label": "a1[4:0]", "sig": "/tb_regfile/a1", "radix": "dec", "color": "#58A6FF"},
            {"label": "rd1[31:0]", "sig": "/tb_regfile/rd1", "radix": "hex", "color": "#56D364"},
            {"label": "a2[4:0]", "sig": "/tb_regfile/a2", "radix": "dec", "color": "#79C0FF"},
            {"label": "rd2[31:0]", "sig": "/tb_regfile/rd2", "radix": "hex", "color": "#79C0FF"},
        ],
        320, 360,
        cursors=[
            (338, "1st half: old x9\n09090909", "#E3B341"),
            (340, "negedge clk\nwrite x9", "#F85149"),
            (342, "2nd half: new x9\nCAFEF00D", "#3FB950"),
        ],
    )

    # Bonus Lab 5: Pipelined Controller (tb_controller)
    render_waveform(
        "controller_pipeline.vcd", "controller_pipeline.png",
        "Pipelined Control Unit Propagation & FlushE (tb_controller — Lab Exercise 5)",
        "Control signals travel D -> E -> M -> W with their instruction (lw, sw, sub, beq, jal); FlushE clears E",
        [
            {"group": "Clock & Decode Inputs"},
            {"label": "clk", "sig": "/tb_controller/clk", "color": "#E3B341"},
            {"label": "instrD[31:0]", "sig": "/tb_controller/instrD", "radix": "hex", "color": "#58A6FF"},
            {"label": "ImmSrcD[1:0]", "sig": "/tb_controller/ImmSrcD", "radix": "bin", "color": "#79C0FF"},
            {"group": "Execute Stage Control"},
            {"label": "FlushE", "sig": "/tb_controller/FlushE", "color": "#F85149", "highlight_high": True},
            {"label": "ALUControlE", "sig": "/tb_controller/ALUControlE", "radix": "bin", "color": "#D2A8FF"},
            {"label": "ALUSrcE", "sig": "/tb_controller/ALUSrcE", "color": "#D2A8FF"},
            {"label": "ResultSrcE0", "sig": "/tb_controller/ResultSrcE0", "color": "#FFA657", "highlight_high": True},
            {"label": "PCSrcE", "sig": "/tb_controller/PCSrcE", "color": "#F85149", "highlight_high": True},
            {"group": "Memory & Writeback Control"},
            {"label": "MemWriteM", "sig": "/tb_controller/MemWriteM", "color": "#FFA657", "highlight_high": True},
            {"label": "RegWriteM", "sig": "/tb_controller/RegWriteM", "color": "#3FB950", "highlight_high": True},
            {"label": "RegWriteW", "sig": "/tb_controller/RegWriteW", "color": "#56D364", "highlight_high": True},
            {"label": "ResultSrcW", "sig": "/tb_controller/ResultSrcW", "radix": "bin", "color": "#56D364"},
        ],
        10, 115,
        cursors=[
            (30, "lw in E\nRS0=1", "#FFA657"),
            (50, "sw in M\nlw in W", "#3FB950"),
            (60, "beq PCSrcE=1", "#F85149"),
            (100, "FlushE clears jal", "#F85149"),
        ],
    )

    # C. Fetch Stage (tb_step1)
    render_waveform(
        "fetch_stage.vcd", "fetch_stage.png",
        "C. Fetch Stage Verification (tb_step1 — Lab Exercise 7)",
        "Sequential PCF increment (+4/cycle) for cycles 1-12, followed by PCSrcE=1 redirect to PCTargetE=0x00000010",
        [
            {"group": "Clock & Redirect Inputs"},
            {"label": "clk", "sig": "/tb_step1/clk", "color": "#E3B341"},
            {"label": "reset", "sig": "/tb_step1/reset", "color": "#F85149", "highlight_high": True},
            {"label": "PCSrcE", "sig": "/tb_step1/PCSrcE", "color": "#FF7B72", "highlight_high": True},
            {"label": "PCTargetE", "sig": "/tb_step1/PCTargetE", "radix": "hex", "color": "#FFA657"},
            {"group": "Fetch Stage Signals"},
            {"label": "PCNextF", "sig": "/tb_step1/dut/PCNextF", "radix": "hex", "color": "#D2A8FF"},
            {"label": "PCF", "sig": "/tb_step1/PCF", "radix": "hex", "color": "#58A6FF"},
            {"label": "PCPlus4F", "sig": "/tb_step1/PCPlus4F", "radix": "hex", "color": "#79C0FF"},
            {"label": "InstrF", "sig": "/tb_step1/InstrF", "radix": "hex", "color": "#56D364"},
        ],
        10, 175,
        cursors=[
            (20, "C1: PCF=0", "#58A6FF"),
            (140, "C13: PCSrcE=1\ntarget=0x10", "#F85149", "right"),
            (150, "C14: PCF=0x10", "#3FB950", "left"),
        ],
        cycle_marks=[(15 + 10 * c, f"C{c+1}") for c in range(15)],
    )

    # D. Decode Stage (tb_step3)
    render_waveform(
        "decode_stage.vcd", "decode_stage.png",
        "D. Decode Stage: Register File, Extend Unit & Control Decoders (tb_step3 — Lab Exercise 9)",
        "Cycles 12-22: InstrD, PCD, Rs1D/Rs2D, RD1D/RD2D, ImmExtD, and decoded control signals",
        [
            {"group": "Clock & Decode Datapath"},
            {"label": "clk", "sig": "/tb_step3/clk", "color": "#E3B341"},
            {"label": "PCD", "sig": "/tb_step3/PCD", "radix": "hex4", "color": "#79C0FF"},
            {"label": "InstrD", "sig": "/tb_step3/InstrD", "radix": "hex", "color": "#58A6FF"},
            {"label": "Rs1D", "sig": "/tb_step3/dut/Rs1D", "radix": "dec", "color": "#D2A8FF"},
            {"label": "Rs2D", "sig": "/tb_step3/dut/Rs2D", "radix": "dec", "color": "#D2A8FF"},
            {"label": "RD1D", "sig": "/tb_step3/RD1D", "radix": "hex", "color": "#56D364"},
            {"label": "RD2D", "sig": "/tb_step3/RD2D", "radix": "hex", "color": "#56D364"},
            {"label": "ImmExtD", "sig": "/tb_step3/ImmExtD", "radix": "hex", "color": "#FFA657"},
            {"group": "Decoder Control Outputs"},
            {"label": "ImmSrcD", "sig": "/tb_step3/ImmSrcD", "radix": "bin", "color": "#FFA657"},
            {"label": "RegWriteD", "sig": "/tb_step3/RegWriteD", "color": "#3FB950", "highlight_high": True},
            {"label": "ALUSrcD", "sig": "/tb_step3/ALUSrcD", "color": "#79C0FF", "highlight_high": True},
            {"label": "MemWriteD", "sig": "/tb_step3/MemWriteD", "color": "#F85149", "highlight_high": True},
            {"label": "ResultSrcD", "sig": "/tb_step3/ResultSrcD", "radix": "bin", "color": "#D2A8FF"},
            {"label": "BranchD", "sig": "/tb_step3/BranchD", "color": "#FF7B72", "highlight_high": True},
            {"label": "JumpD", "sig": "/tb_step3/JumpD", "color": "#FF7B72", "highlight_high": True},
            {"label": "ALUControlD", "sig": "/tb_step3/ALUControlD", "radix": "bin", "color": "#E3B341"},
        ],
        125, 240,
        cursors=[
            (150, "C14: sub\nALUCtl=001", "#E3B341"),
            (160, "C15: sw\nImm=0x54", "#F85149"),
            (170, "C16: lw\nResSrc=01", "#56D364"),
            (190, "C18: jal\nJump=1", "#FF7B72"),
            (230, "C22: beq\nBr=1", "#FF7B72"),
        ],
        cycle_marks=[(15 + 10 * c, f"C{c+1}") for c in range(11, 22)],
    )

    # E. Execute Stage (tb_step4)
    render_waveform(
        "execute_stage.vcd", "execute_stage.png",
        "E. Execute Stage: ALU, Branch Target & Closed PC Loop (tb_step4 — Lab Exercise 10)",
        "Cycles 15-26: sw/lw address calc, jal redirect (C19 -> 0x48), and taken final beq (C24 -> 0x50)",
        [
            {"group": "Clock & Stage PC"},
            {"label": "clk", "sig": "/tb_step4/clk", "color": "#E3B341"},
            {"label": "PCF", "sig": "/tb_step4/PCF", "radix": "hex4", "color": "#79C0FF"},
            {"label": "PCE", "sig": "/tb_step4/PCE", "radix": "hex4", "color": "#58A6FF"},
            {"group": "Execute Operands & ALU"},
            {"label": "SrcAE", "sig": "/tb_step4/SrcAE", "radix": "hex", "color": "#56D364"},
            {"label": "SrcBE", "sig": "/tb_step4/SrcBE", "radix": "hex", "color": "#56D364"},
            {"label": "ALUControlE", "sig": "/tb_step4/ALUControlE", "radix": "bin", "color": "#E3B341"},
            {"label": "ALUResultE", "sig": "/tb_step4/ALUResultE", "radix": "hex", "color": "#D2A8FF"},
            {"label": "ZeroE", "sig": "/tb_step4/ZeroE", "color": "#FFA657", "highlight_high": True},
            {"group": "Branch / Jump Target"},
            {"label": "PCTargetE", "sig": "/tb_step4/PCTargetE", "radix": "hex4", "color": "#FFA657"},
            {"label": "PCSrcE", "sig": "/tb_step4/PCSrcE", "color": "#F85149", "highlight_high": True},
        ],
        155, 280,
        cursors=[
            (170, "C16: sw\nAddr=0x84", "#D2A8FF"),
            (180, "C17: lw\nAddr=0x60", "#56D364"),
            (200, "C19: jal\nPCSrcE=1", "#F85149"),
            (250, "C24: beq\nZero=1,PCSrc=1", "#F85149"),
        ],
        cycle_marks=[(15 + 10 * c, f"C{c+1}") for c in range(14, 26)],
    )

    # F. Memory & Writeback Stages (complete_processor.vcd — riscvtest cycles 15-28)
    render_waveform(
        "complete_processor.vcd", "memory_writeback.png",
        "F. Memory Access & Writeback Stages (tb_top / riscvtest — Complete Processor)",
        "Cycles 15-28: sw M[96]=7 (C18), lw x2=7 (C19->C20), jal x3=0x44 (C23), add x2=25 & sw M[100]=25 (C26)",
        [
            {"group": "Clock & Cycle"},
            {"label": "clk", "sig": "/tb_top/clk", "color": "#E3B341"},
            {"label": "cycle", "sig": "/tb_top/cycle", "radix": "dec", "color": "#8B949E"},
            {"group": "Memory Stage (MEM)"},
            {"label": "ALUResultM", "sig": "/tb_top/dut/rv/dp/ALUResultM", "radix": "hex", "color": "#58A6FF"},
            {"label": "WriteDataM", "sig": "/tb_top/dut/rv/dp/WriteDataM", "radix": "hex", "color": "#FFA657"},
            {"label": "ReadDataM", "sig": "/tb_top/dut/rv/dp/ReadDataM", "radix": "hex", "color": "#D2A8FF"},
            {"label": "MemWriteM", "sig": "/tb_top/dut/rv/dp/MemWriteM", "color": "#F85149", "highlight_high": True},
            {"group": "Writeback Stage (WB)"},
            {"label": "RegWriteW", "sig": "/tb_top/dut/rv/dp/RegWriteW", "color": "#3FB950", "highlight_high": True},
            {"label": "RdW", "sig": "/tb_top/dut/rv/dp/RdW", "radix": "dec", "color": "#56D364"},
            {"label": "ResultW", "sig": "/tb_top/dut/rv/dp/ResultW", "radix": "hex", "color": "#56D364"},
        ],
        155, 295,
        cursors=[
            (190, "C18: sw\nM[96]=7", "#F85149"),
            (200, "C19: lw\nRD=7", "#D2A8FF"),
            (210, "C20: WB\nx2<-7", "#3FB950"),
            (240, "C23: jal\nx3<-0x44", "#58A6FF"),
            (270, "C26: x2<-25\nM[100]=25", "#F85149"),
        ],
        cycle_marks=[(15 + 10 * c, f"C{c+1}") for c in range(14, 28)],
    )

    # G. Forwarding (forwarding.vcd — t1_forward)
    render_waveform(
        "forwarding.vcd", "forwarding.png",
        "G. Data Hazard Forwarding Paths (tb_top / t1_forward — Lab Exercise 13)",
        "EX/MEM (10) & MEM/WB (01) forwarding, Memory-over-Writeback priority (C9), and x0 suppression (C11)",
        [
            {"group": "Clock & Cycle"},
            {"label": "clk", "sig": "/tb_top/clk", "color": "#E3B341"},
            {"label": "cycle", "sig": "/tb_top/cycle", "radix": "dec", "color": "#8B949E"},
            {"group": "Hazard Inputs (E, M, W)"},
            {"label": "Rs1E", "sig": "/tb_top/dut/rv/dp/Rs1E", "radix": "dec", "color": "#58A6FF"},
            {"label": "Rs2E", "sig": "/tb_top/dut/rv/dp/Rs2E", "radix": "dec", "color": "#79C0FF"},
            {"label": "RdM", "sig": "/tb_top/dut/rv/dp/RdM", "radix": "dec", "color": "#FFA657"},
            {"label": "RegWriteM", "sig": "/tb_top/dut/rv/RegWriteM", "color": "#FFA657", "highlight_high": True},
            {"label": "RdW", "sig": "/tb_top/dut/rv/dp/RdW", "radix": "dec", "color": "#56D364"},
            {"label": "RegWriteW", "sig": "/tb_top/dut/rv/RegWriteW", "color": "#56D364", "highlight_high": True},
            {"group": "Forwarding Selects & Forwarded Operands"},
            {"label": "ForwardAE", "sig": "/tb_top/dut/rv/ForwardAE", "radix": "bin", "color": "#F85149", "highlight_nz": True},
            {"label": "ForwardBE", "sig": "/tb_top/dut/rv/ForwardBE", "radix": "bin", "color": "#FF7B72", "highlight_nz": True},
            {"label": "SrcAE", "sig": "/tb_top/dut/rv/dp/SrcAE", "radix": "hex", "color": "#D2A8FF"},
            {"label": "WriteDataE", "sig": "/tb_top/dut/rv/dp/WriteDataE", "radix": "hex", "color": "#79C0FF"},
        ],
        35, 195,
        cursors=[
            (60, "C5: FAE=01\nFBE=10", "#FFA657"),
            (100, "C9: RdM=RdW=1\nMEM wins (10/10)", "#F85149"),
            (120, "C11: x0 no fwd\nFAE=00,FBE=01", "#3FB950"),
            (140, "C13: sw data\nFBE=10", "#79C0FF"),
        ],
        cycle_marks=[(15 + 10 * c, f"C{c+1}") for c in range(2, 18)],
    )

    # H. Load-Use Stall (load_use_stall.vcd — t2_lwstall)
    render_waveform(
        "load_use_stall.vcd", "load_use_stall.png",
        "H. Load-Use Hazard Detection, Pipeline Stall & Bubble Insertion (tb_top / t2_lwstall — Lab Exercise 14)",
        "Stall cycles C9 (rs1), C12 (rs2), C15 (sw data), C21 (base addr): StallF=StallD=FlushE=1, followed by WB forwarding",
        [
            {"group": "Clock & Cycle"},
            {"label": "clk", "sig": "/tb_top/clk", "color": "#E3B341"},
            {"label": "cycle", "sig": "/tb_top/cycle", "radix": "dec", "color": "#8B949E"},
            {"group": "Load-Use Detection Inputs"},
            {"label": "ResultSrcE0", "sig": "/tb_top/dut/rv/ResultSrcE0", "color": "#FFA657", "highlight_high": True},
            {"label": "RdE", "sig": "/tb_top/dut/rv/dp/RdE", "radix": "dec", "color": "#FFA657"},
            {"label": "Rs1D", "sig": "/tb_top/dut/rv/dp/Rs1D", "radix": "dec", "color": "#58A6FF"},
            {"label": "Rs2D", "sig": "/tb_top/dut/rv/dp/Rs2D", "radix": "dec", "color": "#79C0FF"},
            {"label": "Rs1E", "sig": "/tb_top/dut/rv/dp/Rs1E", "radix": "dec", "color": "#D2A8FF"},
            {"label": "Rs2E", "sig": "/tb_top/dut/rv/dp/Rs2E", "radix": "dec", "color": "#D2A8FF"},
            {"group": "Stall, Bubble Flush & Post-Stall Forwarding"},
            {"label": "StallF", "sig": "/tb_top/dut/rv/StallF", "color": "#F85149", "highlight_high": True},
            {"label": "StallD", "sig": "/tb_top/dut/rv/StallD", "color": "#F85149", "highlight_high": True},
            {"label": "FlushE", "sig": "/tb_top/dut/rv/FlushE", "color": "#FF7B72", "highlight_high": True},
            {"label": "ForwardAE", "sig": "/tb_top/dut/rv/ForwardAE", "radix": "bin", "color": "#3FB950", "highlight_nz": True},
            {"label": "ForwardBE", "sig": "/tb_top/dut/rv/ForwardBE", "radix": "bin", "color": "#56D364", "highlight_nz": True},
        ],
        85, 255,
        cursors=[
            (100, "C9: STALL\nRs1D=RdE=4", "#F85149"),
            (130, "C12: STALL\nRs2D=RdE=6", "#F85149"),
            (160, "C15: STALL\nsw x8", "#F85149"),
            (220, "C21: STALL\nlw base x11", "#F85149"),
        ],
        cycle_marks=[(15 + 10 * c, f"C{c+1}") for c in range(7, 24)],
    )

    # I. Branch & Jump Control Hazards (branch_flush.vcd — t3_branch)
    render_waveform(
        "branch_flush.vcd", "branch_flush.png",
        "I. Branch & Jump Control Hazards and Pipeline Flushing (tb_top / t3_branch — Lab Exercise 15)",
        "Backward jal loop (C8, C14), taken beq exiting loop (C31), load-use stall + taken beq (C35->C37), and forward jal",
        [
            {"group": "Clock & Cycle"},
            {"label": "clk", "sig": "/tb_top/clk", "color": "#E3B341"},
            {"label": "cycle", "sig": "/tb_top/cycle", "radix": "dec", "color": "#8B949E"},
            {"group": "Fetch / Decode PC & Instruction"},
            {"label": "PCF", "sig": "/tb_top/dut/rv/dp/PCF", "radix": "hex4", "color": "#58A6FF"},
            {"label": "InstrD", "sig": "/tb_top/dut/rv/dp/InstrD", "radix": "hex", "color": "#79C0FF"},
            {"label": "PCE", "sig": "/tb_top/dut/rv/dp/PCE", "radix": "hex4", "color": "#D2A8FF"},
            {"group": "Branch Resolution & Flush"},
            {"label": "ZeroE", "sig": "/tb_top/dut/rv/dp/ZeroE", "color": "#FFA657", "highlight_high": True},
            {"label": "PCSrcE", "sig": "/tb_top/dut/rv/dp/PCSrcE", "color": "#F85149", "highlight_high": True},
            {"label": "PCTargetE", "sig": "/tb_top/dut/rv/dp/PCTargetE", "radix": "hex4", "color": "#FFA657"},
            {"label": "FlushD", "sig": "/tb_top/dut/rv/FlushD", "color": "#FF7B72", "highlight_high": True},
            {"label": "FlushE", "sig": "/tb_top/dut/rv/FlushE", "color": "#FF7B72", "highlight_high": True},
            {"label": "StallD", "sig": "/tb_top/dut/rv/StallD", "color": "#E3B341", "highlight_high": True},
        ],
        285, 475,
        cursors=[
            (320, "C31: beq taken\n-> 0x18 (Flush)", "#F85149"),
            (360, "C35: lw->beq\nSTALL", "#E3B341"),
            (380, "C37: beq taken\n-> 0x2C (Flush)", "#F85149"),
            (430, "C42: jal fwd\n-> 0x3C", "#58A6FF"),
            (460, "C45: beq\n-> 0x44", "#F85149"),
        ],
        cycle_marks=[(15 + 10 * c, f"C{c+1}") for c in range(27, 46)],
    )

    # J. Complete Processor End-to-End (complete_processor.vcd — riscvtest.s cycles 1-29)
    render_waveform(
        "complete_processor.vcd", "complete_processor.png",
        "J. Complete 5-Stage Pipelined RISC-V Processor Executing riscvtest.s (tb_top — Lab Exercise 15)",
        "All 5 stages + hazard unit: Forwarding (C5-11), Taken beq flush (C11), Load-use stall (C18), M[96]=7 (C18), jal flush (C21), M[100]=25 (C26), Loop",
        [
            {"group": "Clock & Fetch / Decode"},
            {"label": "clk", "sig": "/tb_top/clk", "color": "#E3B341"},
            {"label": "PCF", "sig": "/tb_top/dut/rv/dp/PCF", "radix": "hex4", "color": "#58A6FF"},
            {"label": "InstrD", "sig": "/tb_top/dut/rv/dp/InstrD", "radix": "hex", "color": "#79C0FF"},
            {"group": "Execute Stage"},
            {"label": "ALUResultE", "sig": "/tb_top/dut/rv/dp/ALUResultE", "radix": "hex", "color": "#D2A8FF"},
            {"label": "PCSrcE", "sig": "/tb_top/dut/rv/dp/PCSrcE", "color": "#F85149", "highlight_high": True},
            {"group": "Memory & Writeback Stages"},
            {"label": "MemWriteM", "sig": "/tb_top/dut/rv/dp/MemWriteM", "color": "#F85149", "highlight_high": True},
            {"label": "ALUResultM", "sig": "/tb_top/dut/rv/dp/ALUResultM", "radix": "hex4", "color": "#FFA657"},
            {"label": "WriteDataM", "sig": "/tb_top/dut/rv/dp/WriteDataM", "radix": "hex4", "color": "#FFA657"},
            {"label": "RegWriteW", "sig": "/tb_top/dut/rv/dp/RegWriteW", "color": "#3FB950", "highlight_high": True},
            {"label": "RdW", "sig": "/tb_top/dut/rv/dp/RdW", "radix": "dec", "color": "#56D364"},
            {"label": "ResultW", "sig": "/tb_top/dut/rv/dp/ResultW", "radix": "hex4", "color": "#56D364"},
            {"group": "Hazard Unit"},
            {"label": "ForwardAE", "sig": "/tb_top/dut/rv/ForwardAE", "radix": "bin", "color": "#FFA657", "highlight_nz": True},
            {"label": "ForwardBE", "sig": "/tb_top/dut/rv/ForwardBE", "radix": "bin", "color": "#FF7B72", "highlight_nz": True},
            {"label": "StallF/D", "sig": "/tb_top/dut/rv/StallD", "color": "#E3B341", "highlight_high": True},
            {"label": "FlushD", "sig": "/tb_top/dut/rv/FlushD", "color": "#F85149", "highlight_high": True},
            {"label": "FlushE", "sig": "/tb_top/dut/rv/FlushE", "color": "#F85149", "highlight_high": True},
        ],
        15, 305,
        cursors=[
            (120, "C11: beq\nFlush D&E", "#F85149"),
            (190, "C18: STALL\nM[96]=7", "#E3B341"),
            (220, "C21: jal\nFlush D&E", "#F85149"),
            (270, "C26: M[100]=25\n(0x19) PASS", "#3FB950"),
        ],
        cycle_marks=[(15 + 10 * c, f"C{c+1}") for c in range(0, 29, 2)],
        figsize=(16.5, 9.2),
    )


if __name__ == "__main__":
    main()
