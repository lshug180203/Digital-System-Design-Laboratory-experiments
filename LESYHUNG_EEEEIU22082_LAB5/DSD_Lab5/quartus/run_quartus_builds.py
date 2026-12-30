#!/usr/bin/env python3
"""run_quartus_builds.py - Executes Experiment 5 and Experiment 6 Quartus builds
using create_project.tcl / create_project_exp6.tcl and the quartus-fpga-assistant
plugin's validated tool handlers (argument arrays, timeouts, structured report parsing).
Never programs physical hardware (runs JTAG 'detect' only)."""

import json
import subprocess
import sys
from pathlib import Path

PLUGIN_ROOT = Path(r"C:\Users\ADMIN\.gemini\config\plugins\quartus-fpga-assistant")
sys.path.insert(0, str(PLUGIN_ROOT))

# Import REGISTRY directly from plugin tools without hijacking stdout
from mcp_server.tools import compilation, environment, ip_manager, programmer, project, reports, timing
from mcp_server.utils.log_manager import log_operation

TOOLS = {}
for mod in (environment, project, compilation, timing, reports, ip_manager, programmer):
    for t in mod.TOOLS:
        TOOLS[t["name"]] = t["handler"]


def invoke(name, **kwargs):
    print(f"==> Calling {name}({kwargs})", flush=True)
    res = TOOLS[name](kwargs)
    status = res.get("status", "ok") if isinstance(res, dict) else "ok"
    log_operation(name, kwargs, status)
    print(f"    status={status}", flush=True)
    return res


def main():
    q_root = Path(__file__).resolve().parent
    ex5_dir = q_root
    ex6_dir = q_root / "exp6_board"

    results = {}
    results["detect"] = invoke("quartus_detect")
    results["version"] = invoke("quartus_version")
    results["device_check"] = invoke(
        "quartus_device_check", board="DE2-115", family="Cyclone IV E", device="EP4CE115F29C7N"
    )
    results["ip_check"] = invoke("quartus_ip_check", board="DE2-115")

    quartus_bin = Path(results["detect"]["installations"][0]["bin_dir"])
    quartus_sh = quartus_bin / "quartus_sh.exe"

    # 1. Create Experiment 5 project via Tcl script
    print("==> Running quartus_sh -t create_project.tcl (Experiment 5)", flush=True)
    p5 = subprocess.run(
        [str(quartus_sh), "-t", "create_project.tcl"],
        cwd=str(ex5_dir),
        capture_output=True,
        text=True,
        timeout=120,
        shell=False,
    )
    results["ex5_tcl_create"] = {
        "returncode": p5.returncode,
        "stdout": p5.stdout,
        "stderr": p5.stderr,
    }
    if p5.returncode != 0:
        raise SystemExit(f"Ex5 Tcl project creation failed:\n{p5.stdout}\n{p5.stderr}")

    ex5_qpf = str(ex5_dir / "lab8.qpf")
    results["ex5_project_info"] = invoke("quartus_project_info", project=ex5_qpf)
    results["ex5_compile"] = invoke("quartus_compile", project=ex5_qpf, max_messages=100)
    results["ex5_timing"] = invoke("quartus_timing", project=ex5_qpf, worst_paths=10)
    results["ex5_reports_overview"] = invoke("quartus_read_reports", project=ex5_qpf)
    results["ex5_error_analysis"] = invoke(
        "quartus_error_analyzer", project=ex5_qpf, include_warnings=True, max_items=100
    )

    # 2. Create Experiment 6 extended board project via Tcl script
    print("==> Running quartus_sh -t create_project_exp6.tcl (Experiment 6)", flush=True)
    p6 = subprocess.run(
        [str(quartus_sh), "-t", "create_project_exp6.tcl"],
        cwd=str(ex6_dir),
        capture_output=True,
        text=True,
        timeout=120,
        shell=False,
    )
    results["ex6_tcl_create"] = {
        "returncode": p6.returncode,
        "stdout": p6.stdout,
        "stderr": p6.stderr,
    }
    if p6.returncode != 0:
        raise SystemExit(f"Ex6 Tcl project creation failed:\n{p6.stdout}\n{p6.stderr}")

    ex6_qpf = str(ex6_dir / "lab8_exp6.qpf")
    results["ex6_project_info"] = invoke("quartus_project_info", project=ex6_qpf)
    results["ex6_compile"] = invoke("quartus_compile", project=ex6_qpf, max_messages=100)
    results["ex6_timing"] = invoke("quartus_timing", project=ex6_qpf, worst_paths=10)
    results["ex6_reports_overview"] = invoke("quartus_read_reports", project=ex6_qpf)
    results["ex6_error_analysis"] = invoke(
        "quartus_error_analyzer", project=ex6_qpf, include_warnings=True, max_items=100
    )

    # 3. Read-only JTAG hardware detection (NEVER program without user approval!)
    ex5_sof = str(ex5_dir / "output_files" / "lab8.sof")
    results["jtag_detect"] = invoke("quartus_program", action="detect", programming_file=ex5_sof)

    out_json = q_root / "quartus_build_results.json"
    out_json.write_text(json.dumps(results, indent=2, default=str), encoding="utf-8")
    print(f"==> Saved full Quartus build results to {out_json}", flush=True)


if __name__ == "__main__":
    main()
