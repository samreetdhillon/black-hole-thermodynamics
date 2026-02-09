'''
Metrics calculations for black hole properties: horizons, entropy, temperature.
Includes Kerr-Newman and AdS-Schwarzschild cases.
All quantities are expressed in natural units: G = c = ħ = k_B = 1
'''
import numpy as np

def calculate_horizons(M, a, Q):
    """Returns (outer_horizon, inner_horizon). Returns None if extremal limit exceeded."""
    discriminant = M**2 - a**2 - Q**2
    if discriminant < 0:
        return None, None
    
    r_plus = M + np.sqrt(discriminant)
    r_minus = M - np.sqrt(discriminant)
    return r_plus, r_minus

def bekenstein_hawking_entropy(M, a, Q):
    """Calculates Entropy S = A / 4 (in G=c=hbar=1 units)."""
    r_plus, _ = calculate_horizons(M, a, Q)
    if r_plus is None:
        return np.nan  # No horizon, no entropy
    # Area of a Kerr-Newman black hole: A = 4 * pi * (r_plus^2 + a^2)
    area = 4 * np.pi * (r_plus**2 + a**2)
    return area / 4

def hawking_temperature(M, a, Q):
    """Calculates Temperature T = kappa / 2pi."""
    r_plus, r_minus = calculate_horizons(M, a, Q)
    if r_plus is None or np.isclose(r_plus, r_minus):
        return np.nan  # Extremal black holes have T = 0
    
    # Surface gravity kappa for Kerr-Newman
    numerator = r_plus - r_minus
    denominator = 2 * (r_plus**2 + a**2)
    kappa = numerator / denominator
    return kappa / (2 * np.pi)

def ads_schwarzschild_temperature(M, L=1.0):
    """
    Calculates Temperature for a Schwarzschild black hole in AdS space.
    L is the AdS curvature radius.
    """
    # First, find the horizon radius r_h by solving: 
    # r_h^3/L^2 + r_h - 2M = 0
    # We'll use numpy's polynomial solver for r_h
    coeffs = [1/L**2, 0, 1, -2*M]
    roots = np.roots(coeffs)
    
    # We want the real positive root
    r_h = np.real(roots[np.isreal(roots) & (np.real(roots) > 0)][0])
    
    # T = (3*r_h^2 / L^2 + 1) / (4 * pi * r_h)
    temp = (3 * r_h**2 / L**2 + 1) / (4 * np.pi * r_h)
    return temp, r_h