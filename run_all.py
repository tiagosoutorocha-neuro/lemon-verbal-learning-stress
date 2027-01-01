"""Run the whole study, from the raw files to the final check.

    python run_all.py
    python run_all.py --from "D:/data/MPI_LEMON_required"

--from (folder or zip with an earlier download) and --download (ignore other copies on
this computer) are passed to scripts/00_get_data.py.
"""
import platform
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STEPS = [
    "00_get_data.py",
    "01_prepare_data.py",
    "02_cohort_differences.py",
    "03_within_cohort.py",
    "04_slope_comparisons.py",
    "05_attenuation.py",
    "06_sensitivity.py",
    "07_network.py",
    "08_figures.py",
    "09_check_results.py",
]
PACKAGES = ["numpy", "pandas", "scipy", "statsmodels", "matplotlib"]


def main():
    lines = [f"Python {platform.python_version()} on {platform.system()} {platform.machine()}"]
    lines += [f"{name} {version(name)}" for name in PACKAGES]
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results" / "session_info.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    for step in STEPS:
        print(f"\n== {step}", flush=True)
        extra = sys.argv[1:] if step == "00_get_data.py" else []
        done = subprocess.run([sys.executable, str(ROOT / "scripts" / step), *extra])
        if done.returncode:
            sys.exit(f"\n{step} failed. Nothing after it was run.")


if __name__ == "__main__":
    main()
