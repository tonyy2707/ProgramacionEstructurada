from random import choice

print("---JUEGO DEL GATO---")
print("Elige el modo de juego:")
print("1) Jugador vs CPU")
print("2) Jugador vs Jugador")

# Elegimos modo de juego
modo = 0
while modo != 1 and modo != 2:
    entrada = input("Ingresa 1 o 2: ")
    if entrada.isdigit():
        modo = int(entrada)
    else:
        modo = 0

# Combinaciones ganadoras usando números de casillas 1-9
# (filas, columnas y diagonales)
combinaciones_ganadoras = [
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9),
    (1, 4, 7),
    (2, 5, 8),
    (3, 6, 9),
    (1, 5, 9),
    (3, 5, 7)
]

jugar_otra_vez = "S"

while jugar_otra_vez.upper() == "S":
    # Creamos el tablero como matriz 
    tablero = [
        ["1", "2", "3"],
        ["4", "5", "6"],
        ["7", "8", "9"]
    ]

    # X siempre empieza
    turno = "X"
    juego_terminado = False
    ganador = None

    # Bucle principal del juego
    while not juego_terminado:
        # Mostramos el tablero con print multilinea
        print("""
 {} | {} | {}
---+---+---
 {} | {} | {}
---+---+---
 {} | {} | {}
""".format(
    tablero[0][0], tablero[0][1], tablero[0][2],
    tablero[1][0], tablero[1][1], tablero[1][2],
    tablero[2][0], tablero[2][1], tablero[2][2]
))

        # Indicamos de quién es el turno
        if modo == 2:
            # Jugador vs Jugador
            if turno == "X":
                print("Turno del Jugador 1 (X)")
            else:
                print("Turno del Jugador 2 (O)")
            es_cpu = False
        else:
            # Jugador vs CPU
            if turno == "X":
                print("Tu turno (X)")
                es_cpu = False
            else:
                print("Turno del CPU (O)")
                es_cpu = True

        # ELEGIR CASILLA
        casilla_valida = False

        while not casilla_valida:
            if es_cpu:
                # CPU elige una casilla libre al azar
                casillas_libres = []

                # Revisamos cada casilla de 1 a 9
                # y si no tiene X u O, la agregamos a la lista
                # Casilla 1
                if tablero[0][0] != "X" and tablero[0][0] != "O":
                    casillas_libres.append(1)
                # Casilla 2
                if tablero[0][1] != "X" and tablero[0][1] != "O":
                    casillas_libres.append(2)
                # Casilla 3
                if tablero[0][2] != "X" and tablero[0][2] != "O":
                    casillas_libres.append(3)
                # Casilla 4
                if tablero[1][0] != "X" and tablero[1][0] != "O":
                    casillas_libres.append(4)
                # Casilla 5
                if tablero[1][1] != "X" and tablero[1][1] != "O":
                    casillas_libres.append(5)
                # Casilla 6
                if tablero[1][2] != "X" and tablero[1][2] != "O":
                    casillas_libres.append(6)
                # Casilla 7
                if tablero[2][0] != "X" and tablero[2][0] != "O":
                    casillas_libres.append(7)
                # Casilla 8
                if tablero[2][1] != "X" and tablero[2][1] != "O":
                    casillas_libres.append(8)
                # Casilla 9
                if tablero[2][2] != "X" and tablero[2][2] != "O":
                    casillas_libres.append(9)

                # Elegimos una casilla aleatoria de las libres
                casilla = choice(casillas_libres)
                casilla_valida = True
                print("El CPU eligió la casilla:", casilla)

            else:
                # Turno de un jugador humano
                entrada_casilla = input("Elige una casilla (1-9): ")

                # Revisamos que sea número
                if not entrada_casilla.isdigit():
                    print("Debes escribir un número del 1 al 9.")
                    continue

                casilla = int(entrada_casilla)

                # Revisamos que esté en rango
                if casilla < 1 or casilla > 9:
                    print("Casilla inválida. Debe ser un número del 1 al 9.")
                    continue

                # Convertimos número de casilla a fila y columna
                indice = casilla - 1
                fila = indice // 3
                columna = indice % 3

                # Revisamos si está ocupada
                if tablero[fila][columna] == "X" or tablero[fila][columna] == "O":
                    print("Esa casilla ya está ocupada. Elige otra.")
                else:
                    casilla_valida = True

            # Si es CPU, calculamos fila y columna aquí
            if es_cpu:
                indice = casilla - 1
                fila = indice // 3
                columna = indice % 3

        # COLOCAR LA FIGURA
        tablero[fila][columna] = turno

        # VERIFICAR SI HAY GANADOR
        hay_ganador = False

        # Recorremos cada combinación ganadora
        for combo in combinaciones_ganadoras:
            c1 = combo[0]
            c2 = combo[1]
            c3 = combo[2]

            # Convertimos casilla (1-9) a fila y columna
            indice1 = c1 - 1
            indice2 = c2 - 1
            indice3 = c3 - 1

            f1 = indice1 // 3
            col1 = indice1 % 3

            f2 = indice2 // 3
            col2 = indice2 % 3

            f3 = indice3 // 3
            col3 = indice3 % 3

            v1 = tablero[f1][col1]
            v2 = tablero[f2][col2]
            v3 = tablero[f3][col3]

            # Si los tres son iguales y son X u O, hay ganador
            if v1 == v2 == v3 and (v1 == "X" or v1 == "O"):
                hay_ganador = True
                ganador = turno
                break

        if hay_ganador:
            juego_terminado = True
        else:
            # VERIFICAR SI HAY EMPATE (TABLERO LLENO)
            tablero_lleno = True

            if tablero[0][0] != "X" and tablero[0][0] != "O":
                tablero_lleno = False
            if tablero[0][1] != "X" and tablero[0][1] != "O":
                tablero_lleno = False
            if tablero[0][2] != "X" and tablero[0][2] != "O":
                tablero_lleno = False
            if tablero[1][0] != "X" and tablero[1][0] != "O":
                tablero_lleno = False
            if tablero[1][1] != "X" and tablero[1][1] != "O":
                tablero_lleno = False
            if tablero[1][2] != "X" and tablero[1][2] != "O":
                tablero_lleno = False
            if tablero[2][0] != "X" and tablero[2][0] != "O":
                tablero_lleno = False
            if tablero[2][1] != "X" and tablero[2][1] != "O":
                tablero_lleno = False
            if tablero[2][2] != "X" and tablero[2][2] != "O":
                tablero_lleno = False

            if tablero_lleno:
                juego_terminado = True
                ganador = None
            else:
                # Cambiamos de turno
                if turno == "X":
                    turno = "O"
                else:
                    turno = "X"

    # MOSTRAR TABLERO FINAL
    print("""
 {} | {} | {}
---+---+---
 {} | {} | {}
---+---+---
 {} | {} | {}
""".format(
    tablero[0][0], tablero[0][1], tablero[0][2],
    tablero[1][0], tablero[1][1], tablero[1][2],
    tablero[2][0], tablero[2][1], tablero[2][2]
))

    # Mensaje de resultado final
    if ganador is None:
        print("¡Empate!")
    else:
        if modo == 2:
            if ganador == "X":
                print("¡Ganó el Jugador 1 (X)!")
            else:
                print("¡Ganó el Jugador 2 (O)!")
        else:
            if ganador == "X":
                print("¡Ganaste tú (X)!")
            else:
                print("¡Ganó el CPU (O)!")

    # Preguntar si quieren volver a jugar
    jugar_otra_vez = input("¿Quieres jugar otra vez? (S/N): ")

print("Hasta pronto :D")
