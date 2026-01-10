import random

def inicio_partida(piezas, jugadores):
    random.shuffle(piezas)

    piezas_p1 = piezas[:7]
    piezas_com = piezas[7:14]
    stock = piezas[14:]
    dobles_p1 = []
    dobles_com = []
    init = []
    primer_jugador = []

    piezas_p1 = sorted(piezas_p1, reverse=True)
    piezas_com = sorted(piezas_com, reverse=True)
    stock = sorted(stock)

    dobles_p1 = [p for p in piezas_p1 if p[0] == p[1]]
    dobles_com = [p for p in piezas_com if p[0] == p[1]]

    if len(dobles_p1) == 0 and len(dobles_com) == 0:
        if piezas_p1[0] > piezas_com[0]:
            init = piezas_p1[0]
            primer_jugador = jugadores[1]
        else:
            init = piezas_com[0]
            primer_jugador = jugadores[0]

    elif len(dobles_p1) > 0 and len(dobles_com) == 0:
        init = [dobles_p1[0]]
        piezas_p1.remove(dobles_p1[0])
        primer_jugador = jugadores[1]

    elif len(dobles_p1) == 0 and len(dobles_com) > 0:
        init = [dobles_com[0]]
        piezas_com.remove(dobles_com[0])
        primer_jugador = jugadores[0]

    else:
        if dobles_p1[0] > dobles_com[0]:
            init = [dobles_p1[0]]
            piezas_p1.remove(dobles_p1[0])
            primer_jugador = jugadores[1]
        else:
            init = [dobles_com[0]]
            piezas_com.remove(dobles_com[0])
            primer_jugador = jugadores[0]

    return stock, piezas_p1, piezas_com, init, primer_jugador

def game(stock, p1, com, snake, jugadores, initial_player):
    snake_pieces = len(snake)
    coincidences = 0

    while len(p1) != 0 and len(com) != 0 or snake[0][0] == snake[snake_pieces-1][1] and coincidences == 8:
        snake_pieces += 1

    if snake[0][0] == snake[snake_pieces-1][1] and coincidences == 8:
        return None
    
    elif len(p1) == 0:
        return True
    else:
        return False

piezas = [[0, 0], [0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0,6],
          [1, 1], [1, 2], [1, 3], [1, 4], [1, 5], [1, 6],
          [2, 2], [2, 3], [2, 4], [2, 5], [2, 6],
          [3, 3], [3, 4], [3, 5], [3, 6],
          [4, 4], [4, 5], [4, 6],
          [5, 5], [5, 6],
          [6, 6]]

player = str(input("Ingrese su nombre de jugador\n"))
jugadores = [player,"computer"]

stock, p1, com, pieza_init, initial_player  = inicio_partida(piezas, jugadores)

print("======================================================================")
print("Stock size:", len(stock))
print("Computer pieces:", len(com))
print("\n", pieza_init)
print("Your Pieces:")

for i in range(len(p1)):
    print(i+1,"\b: ", p1[i])

if initial_player == jugadores[0]:
    print("Status: It's your turn to make a move. Enter your command.", player)
else:
    print("Status: Computer is about to make a move. Press Enter to continue...")
        
snake = []
snake.append(pieza_init)  

result = game(stock, p1, com, snake, jugadores, initial_player)

if result == True:
    print("The game is over.", player, "won!!")

elif result == False:
    print("The game is over. The computer won!")

else:
    print("The game is over. Is a draw!")
    
