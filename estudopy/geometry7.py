import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

P1 = np.array([3, 0, 0])
P2 = np.array([0, 4, 0])
P3 = np.array([0, 0, 5])


v1 = P2 - P1  
v2 = P3 - P1  


normal = np.cross(v1, v2)  
A, B, C = normal
D = -np.dot(normal, P1)   

print(f"Equação do plano: {A}x + {B}y + {C}z + {D} = 0")
print(f"ou {A/4:.1f}x + {B/4:.1f}y + {C/4:.1f}z = 15 (forma reduzida)")


Q = np.array([5,5,5])
distancia = abs(A*5 + B*5 + C*5 + D) / np.linalg.norm(normal)
print(f"Distância do sensor ao plano: {distancia:.3f} unidades")


fig = plt.figure(figsize=(10,8))
ax = fig.add_subplot(111, projection='3d')


verts = [list(zip(P1,P2,P3))]
ax.add_collection3d(Poly3DCollection(verts, alpha=0.5, color='cyan'))

ax.scatter(*P1, color='r', s=100, label='P1')
ax.scatter(*P2, color='g', s=100, label='P2')
ax.scatter(*P3, color='b', s=100, label='P3')
ax.scatter(*Q, color='magenta', s=150, label='Sensor Q')

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('Plano Triangular e Sensor do Drone')
plt.legend()
plt.show()