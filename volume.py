import csv
from random import uniform

from tqdm import tqdm


def volume_monte_carlo(N):
    with (
        open(f"./volume/inside_{N}.csv", "w", newline="") as fin,
        open(f"./volume/outside_{N}.csv", "w", newline="") as fout,
    ):
        header = ["n", "x", "y", "z", "vol"]

        win = csv.DictWriter(fin, fieldnames=header)
        wout = csv.DictWriter(fout, fieldnames=header)

        win.writeheader()
        wout.writeheader()

        count = 0

        for i in tqdm(range(N)):
            x = uniform(-1, 1)
            y = uniform(-1, 1)
            z = uniform(-1, 1)
            Rc = x**2 + y**2 + z**2
            Rp = x**2 + y**2
            # Rp = (x - 0.5) ** 2 + y**2

            if Rc <= 1 and Rp <= 0.25:
                count += 1
                vol = 8 * count / (i + 1)
                win.writerow({"n": i + 1, "x": x, "y": y, "z": z, "vol": vol})
            else:
                vol = 8 * count / (i + 1)
                wout.writerow({"n": i + 1, "x": x, "y": y, "z": z, "vol": vol})

    V = 8 * count / N
    print(V)
    return V


def main():
    N = 100
    volume_monte_carlo(N)
    return None


if __name__ == "__main__":
    main()
