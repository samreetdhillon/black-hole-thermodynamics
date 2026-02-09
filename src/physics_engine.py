'''
Physics engine for black hole evaporation simulation.
Calculates luminosity and evaporation time based on black hole mass.
All quantities are expressed in natural units: G = c = ħ = k_B = 1
'''

import numpy as np

def luminosity(M):
    # Toy model for Hawking radiation power.
    # Captures the semiclassical scaling P ∝ 1/M^2
    return 1.0 / (M**2)

def evaporation_time(M_initial):
    """
    Black hole evaporation timescale (scaling only).
    Semiclassical result: t ∝ M^3 (prefactors omitted).
    """
    return M_initial**3