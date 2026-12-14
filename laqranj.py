import numpy as np
import matplotlib.pyplot as plt

# İnterpolyasiya düyünləri (Slayd 6)
xd = [0, 1, 2]
yd = [1, 3, 2]

# i-ci baza çoxhədlisi l_i(x)
def baza(i, x):
    netice = 1.0
    for j in range(len(xd)):
        if j != i:
            netice *= (x - xd[j]) / (xd[i] - xd[j])
    return netice

# Laqranj çoxhədlisi L(x)
def laqranj(x):
    cem = 0.0
    for i in range(len(xd)):
        cem += yd[i] * baza(i, x)
    return cem

# 1) Düyünlərdə yoxlama
for xi, yi in zip(xd, yd):
    print(f"L({xi}) = {laqranj(xi):.1f}, y = {yi}")

# 2) Aralıq nöqtədə qiymət
print(f"L(0.5) = {laqranj(0.5):.3f}")

# 3) Qrafikin qurulması
x = np.linspace(-0.5, 2.5, 200)
y = [laqranj(t) for t in x]
plt.plot(x, y, label="L(x)")
plt.scatter(xd, yd, color="red",
            label="Düyünlər")
plt.legend()
plt.grid(True)
plt.show()
