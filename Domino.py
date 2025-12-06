import random

def shuffle_reparto(piezas):
    piezas_p1 = []
    piezas_com = []
    
    for i in range(7):
        lista_p1 = random.choice(piezas)
        piezas_p1.append(lista_p1)
        piezas.remove(lista_p1)

    for j in range(7):
        lista_com = random.choice(piezas)
        piezas_com.append(lista_com)
        piezas.remove(lista_com)

    return piezas_p1, piezas_com


piezas = [[0, 0], [0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0,6],
          [1, 1], [1, 2], [1, 3], [1, 4], [1, 5], [1, 6],
          [2, 2], [2, 3], [2, 4], [2, 5], [2, 6],
          [3, 3], [3, 4], [3, 5], [3, 6],
          [4, 4], [4, 5], [4, 6],
          [5, 5], [5, 6],
          [6, 6]]

p1, com = shuffle_reparto(piezas)

print("Pieces Player 1", p1)
print("Pieces COM", com)
        
        
    
