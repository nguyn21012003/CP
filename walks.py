import csv
import random

import numpy as np
from tqdm import tqdm


def random_walks(n):
    x = y = z = 0
    x_arr = np.zeros(n)
    y_arr = np.zeros(n)
    z_arr = np.zeros(n)

    for i in tqdm(range(n)):
        x += (random.random() - 0.5) * 2
        y += (random.random() - 0.5) * 2
        z += (random.random() - 0.5) * 2

        x_arr[i] = x
        y_arr[i] = y
        z_arr[i] = z

    return x_arr, y_arr, z_arr


def main():
    random.seed(None)
    n = 2000
    walkers = 10

    for walker in range(walkers):
        with open(f"./walks/walks{walker + 1}.csv", "w", newline="") as w:
            header = [
                "x",
                "y",
                "z",
            ]
            writer = csv.DictWriter(w, fieldnames=header)
            writer.writeheader()

            xa, ya, za = random_walks(n)
            for i in range(n):
                writer.writerow(
                    {
                        "x": xa[i],
                        "y": ya[i],
                        "z": za[i],
                    }
                )
            w.write("\n")

    return True


if __name__ == "__main__":
    main()
