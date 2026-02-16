import matplotlib.pyplot as plt
import numpy as np
def encontrar_posicao(t, p0=(1, 1), v=(4, 3)):
    p = np.array(p0) + t * np.array(v)
    return p


pos_final = encontrar_posicao(5)
print(f"Posição após 5 segundos: {pos_final}")


t_vals = np.linspace(0, 5, 100)
x = 1 + t_vals * 4
y = 1 + t_vals * 3

plt.figure(figsize=(8, 6))
plt.plot(x, y, 'b-', label='Trajetória do robô')
plt.plot(1, 1, 'go', markersize=10, label='Posição inicial P0')
plt.plot(pos_final[0], pos_final[1], 'ro', markersize=10, label='Posição final (t=5)')
plt.grid(True)
plt.axis('equal')
plt.legend()
plt.title('Caminho do Robô Aspirador')
plt.xlabel('x')
plt.ylabel('y')
plt.show()