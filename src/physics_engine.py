import numpy as np

def luminosity(M):
    """Stefan-Boltzmann Law for a black hole (Power output)."""
    # Power P = hbar * c^6 / (G^2 * M^2)
    # Simplified version for visualization:
    return 1.0 / (M**2)

def evaporation_time(M_initial):
    """Calculates life expectancy of a BH: t ~ M^3."""
    # t_evap = 5120 * pi * G^2 * M^3 / (hbar * c^4)
    return M_initial**3