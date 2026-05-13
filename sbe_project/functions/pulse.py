import csv

from numpy import exp, pi, sqrt
from tqdm import tqdm


def amplitude(hbar, chi0):
    E0 = hbar * sqrt(pi) * chi0

    return E0


def IR_pulse(t, td, E0):
    # omega light = egap
    # -> IR Pulse

    # env = E0 * exp(-(t**2) / t_L**2)
    # * cos(omega_L * t)

    # env = E0 * exp(-2 * log(2) * t**2 / t_L**2)
    # This pulse use the pulse in 10.1103/PhysRevLett.92.217403
    env = exp(-(t**2) / td**2)
    return E0 * env / (2 * td)


def writePulse(ntmax, tmin, dt, file, td, E0_IR):
    with open(file, "w", newline="\n") as f:
        f.write(f"E0_IR : {E0_IR} meV\n")
        f.write("-----------------\n")
        header = ["time", "Ex"]
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()
        for nt in tqdm(range(ntmax), desc="Pulse"):
            time = tmin + nt * dt
            E = IR_pulse(time, td, E0_IR)
            writer.writerow({"time": time, "Ex": E})
    return None
