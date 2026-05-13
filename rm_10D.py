from random import uniform
from time import time

import numpy as np
from numba import njit, prange
from numpy import cos, sin
from tqdm import tqdm


def f(x):
    return x**2


def f1(x, y):
    return cos(x**4) + 3 * y**2


def f2(x, y):
    return x * sin(x + y)


def f3(x, y, z):
    return x**2 + y**2 + z**2


@njit
def f4(x1, x2, x3, x4, x5, x6, x7, x8, x9, x10):
    return (x1 + x2 + x3 + x4 + x5 + x6 + x7 + x8 + x9 + x10) ** 2


def monte10D(fx, a, b, N, eps):
    S = np.zeros(N)
    S[0] = 0
    ans = 0
    for i in tqdm(range(N)):
        x1 = uniform(a, b)
        x2 = uniform(a, b)
        x3 = uniform(a, b)
        x4 = uniform(a, b)
        x5 = uniform(a, b)
        x6 = uniform(a, b)
        x7 = uniform(a, b)
        x8 = uniform(a, b)
        x9 = uniform(a, b)
        x10 = uniform(a, b)

        S[i] = fx(x1, x2, x3, x4, x5, x6, x7, x8, x9, x10)
        ans += (b - a) ** 10 * S[i] / N
    return ans


@njit(parallel=True)
def riemann10D(f, a, b, N):
    hx = (b - a) / N
    res = 0.0
    for k1 in prange(N):
        S = 0.0
        x1 = a + (k1 + 0.5) * hx
        for k2 in range(N):
            x2 = a + (k2 + 0.5) * hx
            for k3 in range(N):
                x3 = a + (k3 + 0.5) * hx
                for k4 in range(N):
                    x4 = a + (k4 + 0.5) * hx
                    for k5 in range(N):
                        x5 = a + (k5 + 0.5) * hx
                        for k6 in range(N):
                            x6 = a + (k6 + 0.5) * hx
                            for k7 in range(N):
                                x7 = a + (k7 + 0.5) * hx
                                for k8 in range(N):
                                    x8 = a + (k8 + 0.5) * hx
                                    for k9 in range(N):
                                        x9 = a + (k9 + 0.5) * hx
                                        for k10 in range(N):
                                            x10 = a + (k10 + 0.5) * hx

                                            S += f(
                                                x1, x2, x3, x4, x5, x6, x7, x8, x9, x10
                                            )

        res += S

    return res * hx**10


def main():
    a = 0
    b = 1
    eps = 1e-10
    N = 20000
    start_mc = time()
    ans2 = monte10D(f4, a, b, N, eps)
    end_mc = time()
    print(f" Monter-Carlo là {ans2} với thời gian là {end_mc - start_mc}s \n")

    N = 10
    start_rm = time()
    ans3 = riemann10D(f4, a, b, N)

    end_rm = time()
    print(f" Rieman là {ans3} với thời gian là {end_rm - start_rm}s")

    return None


if __name__ == "__main__":
    main()
