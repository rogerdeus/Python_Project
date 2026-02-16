import numpy as np

def resolver_intersecao():
    
    delta = 4.5
    x1 = 10 + np.sqrt(delta)
    x2 = 10 - np.sqrt(delta)
    
    print("A reta y = x INTERCEPTA o escudo em DOIS pontos:")
    print(f"Ponto 1: ({x1:.3f}, {x1:.3f})")
    print(f"Ponto 2: ({x2:.3f}, {x2:.3f})")

resolver_intersecao()