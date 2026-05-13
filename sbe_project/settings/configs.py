from dataclasses import dataclass, field

import numpy as np
from numpy import pi, sqrt


@dataclass
class Config:
    # Grid parameters
    N: int = 1000
    E_max: float = 300.0  # meV

    # Physical constants
    E_R: float = 4.2  # meV
    hbar: float = 658.5  # meV fs

    # Pulse parameters
    td_IR: float = 25.0  # fs
    chi0: float = 0.01
    detuning: float = 30.0  # meV

    # Relaxation times
    T2: float = 210.0  # fs

    # Time evolution
    tmin: float = -500.0  # fs
    tmax: float = 1500.0
    dt: float = 2.0

    # Bohr radius
    a0_A: float = 125.0  # Ã

    # Derived quantities
    DELTA_EPSILON: float = field(init=False)
    a0_cm: float = field(init=False)
    C_density: float = field(init=False)
    epsilon_n_array: np.ndarray = field(init=False)

    def __post_init__(self):
        self.DELTA_EPSILON = self.E_max / self.N

        self.a0_cm = self.a0_A * 1e-8

        numerator = self.DELTA_EPSILON * sqrt(self.DELTA_EPSILON)
        denominator = 2 * (pi**2) * (self.a0_cm**3) * self.E_R * sqrt(self.E_R)

        self.C_density = numerator / denominator

        self.epsilon_n_array = np.arange(1, self.N + 1) * self.DELTA_EPSILON
