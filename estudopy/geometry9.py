import numpy as np
import matplotlib.pyplot as plt

a = 3
b = 4
c = np.sqrt(a**2 + b**2)  # = 5

print(f"Focos: (±{c}, 0) → (±5, 0)")
print(f"Assíntotas: y = ±({b}/{a})x → y = ±(4/3)x")


x1 = np.linspace(3, 15, 400)
x2 = np.linspace(-15, -3, 400)
y1_pos = (b/a) * np.sqrt(x1**2 - a**2)
y1_neg = -y1_pos
y2_pos = (b/a) * np.sqrt(x2**2 - a**2)
y2_neg = -y2_pos

plt.figure(figsize=(10,7))
plt.plot(x1, y1_pos, 'b-', linewidth=2)
plt.plot(x1, y1_neg, 'b-', linewidth=2)
plt.plot(x2, y2_pos, 'b-', linewidth=2)
plt.plot(x2, y2_neg, 'b-', linewidth=2, label='Hipérbole')


plt.axline((0,0), slope=4/3, color='k', linestyle='--', label='y = ±(4/3)x')
plt.axline((0,0), slope=-4/3, color='k', linestyle='--')

plt.plot([c, -c], [0, 0], 'ro', markersize=10, label='Focos')
plt.grid(True, alpha=0.3)
plt.xlim(-12,12)
plt.ylim(-10,10)
plt.axis('equal')
plt.legend()
plt.title('Hipérbole do Sistema LORAN\n$x^2/9 - y^2/16 = 1$')
plt.show()