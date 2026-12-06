"""SoC helpers shared by every script."""
import numpy as np


def nominal_capacity(parameter_values):
    """Nominal cell capacity in A.h from a PyBaMM parameter set."""
    return parameter_values["Nominal cell capacity [A.h]"]


def get_soc(solution, parameter_values, soc0=1.0):
    """Coulombic SoC from a PyBaMM solution.

    SoC = SoC0 - (charge removed) / (nominal capacity)
    PyBaMM's "Discharge capacity [A.h]" is positive for discharge.
    """
    q = solution["Discharge capacity [A.h]"].entries
    return soc0 - q / nominal_capacity(parameter_values)


def get_neg_stoichiometry(solution):
    """Average negative-electrode stoichiometry, a cross-check for SoC."""
    return solution["Average negative particle stoichiometry"].entries


def rmse(true, est):
    true, est = np.asarray(true), np.asarray(est)
    return float(np.sqrt(np.mean((true - est) ** 2)))
