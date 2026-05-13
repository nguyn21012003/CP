import csv
from random import random, uniform

from numpy import log


def decay(n_init):
    lam = 0.005  # decay rate at const
    t = 0

    with open(f"./decay/N_{n_init}decay.csv", "w") as w:
        header = [
            "t",
            "Delta_N",
            "N",
            "logN",
            "lambda_t",
            "log_lambda_t",
            "lambd_t_Nt",
            "log_lambda_t_Nt",
        ]
        writer = csv.DictWriter(w, fieldnames=header)
        writer.writeheader()
        rows = {}
        while n_init > 0:
            DeltaN = 0
            for i in range(n_init):
                if random() < lam:
                    DeltaN += 1
            t += 1
            n_init -= DeltaN
            if n_init == 0:
                break
            delta_t = 1
            lambd_t = DeltaN / (n_init * delta_t) + 1e-16  # Decay at a funciton of t
            lambd_t_Nt = DeltaN / (delta_t) + 1e-16

            rows = {
                "t": t,
                "Delta_N": DeltaN,
                "N": n_init,
                "logN": log(n_init),
                "lambda_t": lambd_t,
                "log_lambda_t": log(lambd_t),
                "lambd_t_Nt": lambd_t_Nt,
                "log_lambda_t_Nt": log(lambd_t_Nt),
            }
            writer.writerow(rows)
    return None


def main():
    n_init = [10, 100, 1000, 10000, 100000]

    for ni in n_init:
        decay(ni)
    return None


if __name__ == "__main__":
    main()
