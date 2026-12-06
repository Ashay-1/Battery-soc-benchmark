# Battery SoC Estimation Benchmark

Winter internship, BEST Group, IIT Kharagpur (6 Dec 2026 – 6 Jan 2027).
Benchmark of SoC estimators (coulomb counting, OCV lookup, 1RC ECM + EKF)
on DFN-generated ground-truth data with known SoC.

## Setup (once)
- **Windows:** `powershell -ExecutionPolicy Bypass -File setup_windows.ps1`
- **Mac/Linux:** `bash setup_mac_linux.sh`

Then, in a new terminal: `conda activate battery`

## Run
```
python scripts/01_compare_models.py   # SPM vs SPMe vs DFN at 0.1C, 0.5C, 1C, 2C
```

## Layout
| Folder | What goes there |
|---|---|
| `src/` | Shared code (SoC helpers, models, estimators, metrics) |
| `scripts/` | Numbered scripts, one per task (`01_`, `02_`, ...) |
| `notebooks/` | Exploration only; move finished code into `src/` |
| `data/raw/` | Simulated DFN data (not committed; regenerate with scripts) |
| `data/processed/` | Noisy/perturbed datasets used by the estimators |
| `results/figures/` | Generated plots |
| `report/` | Report and slides |
| `notes/` | Daily lab notebook |

## Conventions
- Parameter set: Chen2020 (LG M50, NMC811/graphite), confirm with the group.
- SoC = SoC0 − (discharge capacity) / (nominal capacity). See `src/soc.py`.
- Current is positive for discharge (PyBaMM convention).
