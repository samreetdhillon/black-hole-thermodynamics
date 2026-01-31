# Black Hole Thermodynamics: A Notebook Collection

This repository is a comprehensive computational exploration of Black Hole Thermodynamics, bridging the gap between **General Relativity (GR)** and **Quantum Field Theory (QFT)**. Through interactive Python notebooks, we derive the fundamental properties of event horizons, entropy scaling, and the eventual fate of black holes via Hawking radiation.

---

## Overview

Black holes were once thought to be simple "point-masses" from which nothing could escape. In the 1970s, Hawking, Bekenstein, and others realized they possess thermodynamic properties. This collection visualizes those properties, moving from the classical **Kerr-Newman metric** to the modern **Holographic Principle (AdS/CFT)**.

## Repository Structure

1.  **`01_geometry_and_metrics.ipynb`**: Introduction to the Kerr-Newman metric. Features an interactive horizon visualizer for varying Mass ($M$), Spin ($a$), and Charge ($Q$).
2.  **`02_the_four_laws.ipynb`**: Derivation of the Four Laws of Black Hole Mechanics and the Bekenstein-Hawking entropy formula ($S = A/4$).
3.  **`03_hawking_radiation_qft.ipynb`**: The quantum side. Exploring Bogoliubov transformations, blackbody spectra, and the numerical simulation of black hole evaporation.
4.  **`04_numerical_explorations.ipynb`**: A deep dive into the parameter space. Visualizing entropy heatmaps and the **Extremal Limit** ($M^2 = a^2 + Q^2$).
5.  **`05_ads_cft_extension.ipynb`**: Black holes in Anti-de Sitter space. Visualizing the Hawking-Page phase transition and stable thermal equilibrium.

---

## Setup and Requirements

This project requires Python 3.8+ and the following libraries:

- `numpy` & `scipy`: For numerical solvers and integration.
- `matplotlib` & `plotly`: For 2D/3D visualizations.
- `sympy`: For symbolic GR tensor calculus.
- `ipywidgets`: For interactive slider interfaces.

**Quick Install:**

```bash
pip install -r requirements.txt
jupyter lab
```

---

## Key Physics Visualized

1.  **The Extremal Limit**: Black holes cannot spin or be charged indefinitely. We visualize the boundary where the event horizon disappears, revealing the "Naked Singularity" forbidden by the Cosmic Censorship Hypothesis.
2.  **Negative Heat Capacity**: Unlike standard matter, a Schwarzschild black hole gets hotter as it loses mass. We simulate the "Death Spiral" where the final stages of evaporation lead to a runaway explosion of radiation.
3.  **The Hawking-Page Transition**: In AdS space (the "Gravitational Box"), we demonstrate how black holes can reach a stable phase, modeling the transition between a gas of radiation and a stable black hole state.

---

## Acknowledgments

This collection is inspired by the foundational work of Stephen Hawking, Jacob Bekenstein, and the modern insights provided by the AdS/CFT correspondence in string theory.
