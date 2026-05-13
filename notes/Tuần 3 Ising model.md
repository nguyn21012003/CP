![[Pasted image 20260504223907.png]]


```python
import csv
from random import random, randrange
import numpy as np
from numpy import exp, zeros
def energy(S, J, B, mu):
    sum1 = -J * np.sum(S[:-1] * S[1:])
    sum2 = -B * mu * np.sum(S)
    return sum1 + sum2
def main():
    N = 100
    B = 1
    mu = 0.33
    J = 0.20
    k = 1
    T = 10
    state = zeros(N)
    state[:] = -1
    tmax = 100
    with open("./ising/ising.csv", "w") as w:
        header = ["t", "i", "spin"]
        writer = csv.DictWriter(w, fieldnames=header)
        writer.writeheader()
        for i in range(N):
            writer.writerow({"t": 0, "i": i + 1, "spin": int(state[i])})
        for j in range(1, tmax + 1):
            state_test = state.copy()
            r = int(N * random())
            print(r)
            state_test[r] *= -1
            es = energy(state, J, B, mu)
            et = energy(state_test, J, B, mu)
            dE = et - es
            p = exp(-dE / (k * T))
            if dE <= 0 or p >= random():
                # check if dE > 0 thi bi local minimum -> not valid
                state = state_test
            for i in range(N):
                writer.writerow({"t": j, "i": i + 1, "spin": int(state[i])})
            w.write("\n")
if __name__ == "__main__":
    main()
```