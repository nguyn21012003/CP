## Cơ sở lý thuyết

Xét $N$ hạt electron trong từ trường ngoài được mô tả bằng vector trạng thái sau
$$
\ket{\alpha_{i}}  = \ket{s_{1} s_{2} \dots s_{N}} 
$$trong đó $s_{i} = \pm 1$ tương ứng lần lượt với spin hướng lên $(+)$  hoặc spin hướng xuống $(-)$.
Hamiltonian của hệ có dạng là
$$
H = -J \vec{s}_{i} \cdot \vec{ s }_{i+1} - g \mu_{B} \vec{s}_{i} \cdot \vec{B},
$$trong đó $g$ là hệ số Landé của vật liệu, $\mu_{B}$ là Bohr magneton được định nghĩa là $\frac{e \hbar}{2 m_{e}}$. Số hạng 
$$
H_{s} = J \vec{s}_{i} \cdot \vec{ s }_{i+1}
$$ là tương tác giữa hai hạt mang spin giống hoặc khác nhau. Số hạng còn lại là tương tác với từ trường
$$
H_{B} = g \mu_{B} \vec{s}_{i} \cdot \vec{B}.
$$
Năng lượng của hệ ở trạng thái $\alpha_{k}$ được xác định bởi
$$
\bra{\alpha_{i}} H \ket{\alpha_{i}} =  E_{\alpha_{k}} = -J \sum_{i = 1}^{N - 1} s_{i} s_{i+1} - g \mu_{B} \sum_{i = 1}^{N} s_{i}.
$$
## Kết quả giải số


Để giải được phương trình $E_{\alpha_{k}}$, ta sử dụng phương pháp Monte-Carlo với thuật toán Metropolis. Kết quả