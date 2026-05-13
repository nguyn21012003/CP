
# Tính khối lượng của khối khí

![[Pasted image 20260504214029.png]]

## Hình dạng 3 chiều của khối khí
![[Pasted image 20260504214308.png]]

## Khối lượng của khối khí
Để tính được khối lượng của khối khí này, ta có mối liên hệ giữa mật độ và thể tích
$$
\rho = \frac{m}{V}
$$

trong đó $V = a^3 = 1$. Do đó ta có thể tính được khối lượng

![[Pasted image 20260504214722.png]]

Khối lượng sẽ dao động quanh 1 và hội tụ dận cho tới khi số hạt tăng dần

```python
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
    N = 1000 # Thay doi N
    eps = 1e-3
    s, xarr, yarr, zarr, mass = monte3D(a, b, N, eps)
    cloud(N, xarr, yarr, zarr, mass)
    return None


if __name__ == "__main__":
    main()
```


## Tính thể tích giao nhau
![[Pasted image 20260504221806.png]]

```python
import csv
from random import uniform

from tqdm import tqdm


def volume_monte_carlo(N):
    with (
        open("./volume/inside.csv", "w", newline="") as fin,
        open("./volume/outside.csv", "w", newline="") as fout,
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
            if Rc <= 1 and Rp <= 0.25:
                count += 1
                vol = 8 * count / (i + 1)
                win.writerow({"n": i + 1, "x": x, "y": y, "z": z, "vol": vol})
            else:
                vol = 8 * count / (i + 1)
                wout.writerow({"n": i + 1, "x": x, "y": y, "z": z, "vol": vol})
                
	V = 8 * count / N
    return V


def main():
    N = 10000
    volume_monte_carlo(N)
    return None


if __name__ == "__main__":
    main()
```

### Hình dạng 3D

![[Pasted image 20260504222944.png]]
### Diện tích

Thể tích phần giao

- Hình cầu bán kính $R=1$, tâm tại gốc:

$$x^2+y^2+z^2 \le R^2 = 1$$

- Hình trụ bán kính $r=0.5$, song song trục z, đồng tâm:

$$x^2+y^2 \le r^2 = 0.25$$

$$V_{\text{box}}=8$$
- Diện tích của vùng giao nhau là 
$$V_{\text{box}} = V_{\text{box}} \frac{\text{count}}{N}$$

![[Pasted image 20260504222157.png]]

Theo công thức giải tích là $V_{N} \simeq 1.46$