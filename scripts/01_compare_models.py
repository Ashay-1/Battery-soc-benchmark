"""Week 1, task 1: SPM vs SPMe vs DFN discharge curves at several C-rates.

Run from the project folder:
    python scripts/01_compare_models.py
Saves results/figures/01_model_comparison.png
"""
import os
import sys

import matplotlib.pyplot as plt
import pybamm

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.soc import get_soc, get_neg_stoichiometry  # noqa: E402

PARAM_SET = "Chen2020"  # LG M50, NMC811/graphite. Change after the lab meeting if needed.
C_RATES = [0.1, 0.5, 1, 2]
MODELS = {
    "SPM": pybamm.lithium_ion.SPM,
    "SPMe": pybamm.lithium_ion.SPMe,
    "DFN": pybamm.lithium_ion.DFN,
}

params = pybamm.ParameterValues(PARAM_SET)
print(f"Parameter set: {PARAM_SET}, nominal capacity "
      f"{params['Nominal cell capacity [A.h]']} A.h")

fig, axes = plt.subplots(1, len(C_RATES), figsize=(16, 4), sharey=True)
dfn_1c = None
for ax, c in zip(axes, C_RATES):
    experiment = pybamm.Experiment([f"Discharge at {c}C until 2.5 V"],
                                    period="10 seconds")
    for name, model_cls in MODELS.items():
        sim = pybamm.Simulation(model_cls(), parameter_values=params,
                                experiment=experiment)
        sol = sim.solve()
        soc = get_soc(sol, params)
        ax.plot(soc, sol["Voltage [V]"].entries, label=name)
        if name == "DFN" and c == 1:
            dfn_1c = sol
    ax.set_title(f"{c}C")
    ax.set_xlabel("SoC")
    ax.invert_xaxis()
    ax.grid(alpha=0.3)
axes[0].set_ylabel("Voltage [V]")
axes[0].legend()
fig.tight_layout()

os.makedirs("results/figures", exist_ok=True)
out = "results/figures/01_model_comparison.png"
fig.savefig(out, dpi=150)
print(f"Saved {out}")

# Cross-check: coulombic SoC vs negative-electrode stoichiometry (DFN, 1C)
soc = get_soc(dfn_1c, params)
x_n = get_neg_stoichiometry(dfn_1c)
print(f"DFN 1C: SoC {soc[0]:.3f} -> {soc[-1]:.3f}, "
      f"neg. stoichiometry {x_n[0]:.3f} -> {x_n[-1]:.3f}")
