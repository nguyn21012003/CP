import numpy as np


def func1(x):
    return x**2 - x + 2


def bisection(fx, a, b, N, eps):
    cArray = np.zeros(N)
    aArray = np.zeros(N)
    bArray = np.zeros(N)
    for i in range(N):
        c = (a + b) / 2
        if np.abs(fx(c)) <= eps:
            pass

    return None


def main():
    count = 0
    epsilon = 1e-12
    N = 100
    a = -1
    b = 10

    return None


if __name__ == "__main__":
    main()
