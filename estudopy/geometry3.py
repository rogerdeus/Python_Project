import numpy as np

def calcular_distancia_ponto_reta(a, b, c, ponto):
   
    x0, y0 = ponto
    distancia = abs(a*x0 + b*y0 + c) / np.sqrt(a**2 + b**2)
    return distancia


dist = calcular_distancia_ponto_reta(3, 4, -12, (10, 10))
print(f"Distância da montanha à rota do avião: {dist:.3f} unidades")

if dist < 0.1:
    print("RISCO ALTO DE COLISÃO!")
elif dist < 5:
    print("Atenção – proximidade moderada")
else:
    print("Seguro")