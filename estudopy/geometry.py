import numpy as np

def calcular_vetor_deslocamento(ponto_a, ponto_b):
    a = np.array(ponto_a)
    b = np.array(ponto_b)
    vetor_ab = b - a
    distancia = np.linalg.norm(vetor_ab)
    print(f"vetor de deslocamento AB: {vetor_ab}")
    print(f"distância: {distancia:.3f} unidades")
    return vetor_ab, distancia

A = (2, 3, 0)
B = (7, 10, 0)
calcular_vetor_deslocamento(A, B)