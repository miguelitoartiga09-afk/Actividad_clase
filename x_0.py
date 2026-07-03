tablero = [" " for _ in range(9)]

def mostrar_tablero():
    print(f"{tablero[0]} | {tablero[1]} | {tablero[2]}")
    print("--+---+--")
    print(f"{tablero[3]} | {tablero[4]} | {tablero[5]}")
    print("--+---+--")
    print(f"{tablero[6]} | {tablero[7]} | {tablero[8]}")

def ganador(jugador):
    combinaciones = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a, b, c in combinaciones:
        if tablero[a] == tablero[b] == tablero[c] == jugador:
            return True
    return False

jugador = "X"

for turno in range(9):
    mostrar_tablero()
    posicion = int(input(f"Jugador {jugador}, elige una posición (1-9): ")) - 1

    if tablero[posicion] == " ":
        tablero[posicion] = jugador

        if ganador(jugador):
            mostrar_tablero()
            print(f"¡El jugador {jugador} ganó!")
            break

        jugador = "O" if jugador == "X" else "X"
    else:
        print("Posición ocupada.")
        continue
else:
    mostrar_tablero()
    print("¡Empate!")