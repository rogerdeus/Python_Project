import numpy as np
import matplotlib.pyplot as plt


p = 1
vertice = (0, 0)
foco = (0, p)
diretriz_y = -p

print(f"Vértice: {vertice}")
print(f"Foco: {foco}")
print(f"Equação da diretriz: y = {diretriz_y}")


x = np.linspace(-10, 10, 400)
y = 0.25 * x**2

plt.figure(figsize=(9,6))
plt.plot(x, y, 'b-', linewidth=3, label='Parábola y = 0.25x²')
plt.plot(0, 0, 'ro', markersize=10, label='Vértice (0,0)')
plt.plot(0, p, 'go', markersize=10, label='Foco (0,1)')
plt.axhline(y=-p, color='k', linestyle='--', label='Diretriz y = -1')
plt.grid(True, alpha=0.4)
plt.axis('equal')
plt.legend()
plt.title('Refletor Parabólico – Design de Farol')
plt.show()