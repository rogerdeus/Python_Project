import numpy as np
import matplotlib.pyplot as plt

a = 10
b = 6
c = np.sqrt(a**2 - b**2)  

periélio = a - c    
afélio  = a + c     

print(f"Semieixo maior a = {a}")
print(f"Semieixo menor b = {b}")
print(f"Distância focal c = {c:.1f}")
print(f"Perélio = {periélio:.1f} UA")
print(f"Afélio = {afélio:.1f} UA")


theta = np.linspace(0, 2*np.pi, 400)
x = a * np.cos(theta)
y = b * np.sin(theta)

plt.figure(figsize=(10,6))
plt.plot(x, y, 'b-', linewidth=2, label='Órbita do cometa')
plt.plot([-c, c], [0, 0], 'ro', label='Focos (Sol em um deles)')
plt.plot(0,0, 'yo', markersize=8, label='Centro')
plt.grid(True, alpha=0.3)
plt.axis('equal')
plt.title('Órbita Elíptica do Cometa\n$x^2/100 + y^2/36 = 1$')
plt.legend()
plt.show()