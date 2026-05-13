import csv

import numpy as np
from numpy import exp, imag, log, pi, real, sqrt, zeros, zeros_like
from tqdm import tqdm

from functions.pulse import IR_pulse, amplitude, writePulse
from settings.configs import Config

hbar = Config.hbar
chi0 = Config.chi0


def g_func(n_idx, n1_idx, delta_eps):
    n = n_idx + 1
    n1 = n1_idx + 1
    sn = sqrt(n)
    sn1 = sqrt(n1)
    if abs(sn - sn1) < 1e-12:
        return 2.0 / sqrt(n * delta_eps)
    term1 = 1.0 / sqrt(n * delta_eps)
    term2 = log(np.abs((sn + sn1) / (sn - sn1)))
    return term1 * term2


def E_vector(Y, g_mat, E_R, delta_epsilon):
    f_e = real(Y[0, :])
    f_h = imag(Y[0, :])
    f_sum = f_e + f_h
    sum_term_vector = g_mat @ f_sum
    prefactor = (sqrt(E_R) / pi) * delta_epsilon
    return prefactor * sum_term_vector


def Omega_R_vector(t, Y, g_mat, E_R, td_IR, dE):
    p_n_vector = Y[1, :]
    exponent = -(t**2) / (td_IR**2)
    laser_term_scalar = 0.5 * (hbar * sqrt(pi) / td_IR) * chi0 * exp(exponent)
    sum_term_vector = (sqrt(E_R) / pi) * dE * (g_mat @ p_n_vector)
    return (1.0 / hbar) * (laser_term_scalar + sum_term_vector)


def F(t, Y, g_mat, td_IR, T2, delta_0, E_R, dE, eps_arr):

    dYdt = zeros_like(Y, dtype=complex)
    Y_1 = Y[0, :]
    Y_2 = Y[1, :]
    E_vec = E_vector(Y, g_mat, E_R, dE)
    omega_rabi = Omega_R_vector(t, Y, g_mat, E_R, td_IR, dE)
    a_vec = -2.0 * imag(omega_rabi * np.conjugate(Y_2))
    dYdt[0, :] = a_vec + 1j * a_vec
    term1 = (-1j / hbar) * (eps_arr - delta_0 - E_vec) * Y_2
    term2 = 1j * (1.0 - real(Y_1) - imag(Y_1)) * omega_rabi
    term3 = -Y_2 / T2
    dYdt[1, :] = term1 + term2 + term3
    return dYdt


def rk4(t, Y, dt, g_mat, td_IR, T_2, d0, E_R, dE, eps_arr):
    k1 = F(t, Y, g_mat, td_IR, T_2, d0, E_R, dE, eps_arr)
    k2 = F(t + 0.5 * dt, Y + 0.5 * dt * k1, g_mat, td_IR, T_2, d0, E_R, dE, eps_arr)
    k3 = F(t + 0.5 * dt, Y + 0.5 * dt * k2, g_mat, td_IR, T_2, d0, E_R, dE, eps_arr)
    k4 = F(t + dt, Y + dt * k3, g_mat, td_IR, T_2, d0, E_R, dE, eps_arr)
    return Y + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)


def calculate_ft_energy(time_array, signal_array, energy_axis):
    hbar = Config.hbar
    t = time_array
    dt = t[1] - t[0]
    phase = exp(1j * np.outer(energy_axis, t) / hbar)
    ft = np.sum(signal_array * phase, axis=1) * dt
    return ft


def LinAbsorp(t_evo, P_arr, td, file_save):
    energy_arr = np.linspace(-100, 100, 1000)
    # ===== Fourier Transform =====
    P_omega = calculate_ft_energy(t_evo, P_arr, energy_arr)
    E_t_array = 0.5 * (hbar * sqrt(pi) / td) * exp(-(t_evo**2) / (td**2))
    E_omega = calculate_ft_energy(t_evo, E_t_array, energy_arr)
    chi_omega = P_omega / (E_omega)
    alpha_omega = imag(chi_omega)
    with open(file_save, "w", newline="") as wla:
        header = [
            "PhotonEnergy",
            "Re(Chi)",
            "Im(Chi)",
            "Alpha",
        ]
        writer = csv.DictWriter(wla, fieldnames=header)
        writer.writeheader()
        for i in tqdm(range(len(energy_arr)), desc="Writing Absorption"):
            writer.writerow(
                {
                    "PhotonEnergy": energy_arr[i],
                    "Re(Chi)": real(chi_omega[i]),
                    "Im(Chi)": imag(chi_omega[i]),
                    "Alpha": alpha_omega[i],
                }
            )
    return (energy_arr, chi_omega, alpha_omega)


def main():
    N = Config.N
    Emax = Config.E_max
    E_R = Config.E_R
    delta_E = Emax / N
    a0 = Config.a0_A * 1e-8
    detuning = Config.detuning
    eps_arr = np.arange(1, N + 1) * delta_E

    c_const = delta_E * sqrt(delta_E) / (2 * (pi**2) * (a0**3) * E_R * sqrt(E_R))

    g_matrix = zeros((N, N))
    for i in tqdm(range(N), desc="Precomputing g matrix"):
        for j in range(N):
            g_matrix[i, j] = g_func(i, j, delta_E)

    # Time
    tmax = Config.tmax
    tmin = Config.tmin
    dt = Config.dt
    td_IR = Config.td_IR
    T2 = Config.T2
    time_points = np.arange(tmin, tmax + dt, dt)
    nt = len(time_points)
    rho = zeros((2, N), dtype=complex)
    # ===== Allocate numpy arrays =====
    results_f_e_n = zeros((nt, N), dtype=np.float64)
    results_p_n = zeros((nt, N), dtype=np.complex128)
    results_N_t = zeros(nt, dtype=np.float64)
    P_arr = zeros(nt, dtype=np.complex128)
    results_P_t = zeros(nt, dtype=np.float64)
    # File preparing
    file_LinAbsorp = "./results/LinAbsorp.csv"
    file_Pulse = "./results/Pulse.csv"
    # Pulse
    E0 = amplitude(hbar, chi0)
    writePulse(nt, tmin, dt, file_Pulse, td_IR, E0)
    # ===== Time evolution =====
    for it, t in enumerate(tqdm(time_points, desc="Time Evolution")):
        f_e_n = rho[0, :].real
        p_n = rho[1, :]
        N_t = 2.0 * np.sum(f_e_n * np.arange(1, N + 1) * c_const)
        P_t_complex = np.sum(p_n * np.arange(1, N + 1))
        # ===== Save =====
        results_N_t[it] = N_t
        P_arr[it] = P_t_complex
        results_P_t[it] = np.abs(P_t_complex)
        results_f_e_n[it, :] = f_e_n
        results_p_n[it, :] = p_n
        # ===== RK4 =====
        rho = rk4(t, rho, dt, g_matrix, td_IR, T2, detuning, E_R, delta_E, eps_arr)
    print("-----------Calculating the Linear Absorption Spectra------------")
    file_LinAbsorp = "./results/LinAbsorp.csv"
    LinAbsorp(time_points, P_arr, td_IR, file_LinAbsorp)


if __name__ == "__main__":
    main()
