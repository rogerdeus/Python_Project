import numpy as np
import matplotlib.pyplot as plt

def verificar_sinal(centro, raio, pos_usuario):
    dist = np.linalg.norm(np.array(pos_usuario) - np.array(centro))
    if abs(dist - raio) < 1e-6:
        return "exatamente na borda", dist
    elif dist < raio:
        return "dentro da área de cobertura", dist
    else:
        return "fora da área de cobertura", dist


status, d = verificar_sinal((5,5), 10, (12,10))
print(f"O notebook está {status} (distância = {d:.2f} m)")


theta = np.linspace(0, 2*np.pi, 100)
x_circ = 5 + 10*np.cos(theta)
y_circ = 5 + 10*np.sin(theta)

plt.figure(figsize=(7,7))
plt.plot(x_circ, y_circ, 'b-', label='Área de cobertura (10 m)')
plt.fill(x_circ, y_circ, alpha=0.2, color='lightblue')
plt.plot(5,5, 'ro', label='Roteador')
plt.plot(12,10, 'g*', markersize=15, label='Notebook (P)')
plt.grid(True)
plt.axis('equal')
plt.legend()
plt.title('Área de Cobertura Wi-Fi')
plt.show()