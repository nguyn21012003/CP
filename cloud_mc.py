import csv
from random import random, uniform

import numpy as np
from numpy import zeros
from tqdm import tqdm


def rho(x, y, z):
    return x**2 + y**2 + z**2


def monte3D(a, b, N, eps):
    sum_rho = 0
    ans = 0
    list_x = zeros(N)
    list_y = zeros(N)
    list_z = zeros(N)
    mass_arr = zeros(N)
    for i in tqdm(range(1, N + 1)):
        # x = random()
        # y = random()
        # z = random()
        x = uniform(a, b)
        y = uniform(a, b)
        z = uniform(a, b)

        sum_rho += rho(x, y, z)
        ans = (b - a) ** 3 * sum_rho / (i)
        mass_arr[i - 1] = ans
        list_x[i - 1] = x
        list_y[i - 1] = y
        list_z[i - 1] = z
    return ans, list_x, list_y, list_z, mass_arr


def cloud(n, xarr, yarr, zarr, mass):
    with open(f"./cloud/cloud_{n}.csv", "w", newline="") as cloud:
        header = ["n", "x", "y", "z", "mass"]
        writer = csv.DictWriter(cloud, fieldnames=header)
        writer.writeheader()
        rows = {}
        for i in tqdm(range(n), desc="Writing"):
            rows = {"n": i, "x": xarr[i], "y": yarr[i], "z": zarr[i], "mass": mass[i]}
            writer.writerow(rows)

    return None


def main():
    a = 0
    b = 1
    N = 1000
    eps = 1e-3
    s, xarr, yarr, zarr, mass = monte3D(a, b, N, eps)
    cloud(N, xarr, yarr, zarr, mass)
    return None


if __name__ == "__main__":
    main()
