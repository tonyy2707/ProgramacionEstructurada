#import random #Nos va a importar TODA la librería
from random import choice
from time import sleep
from os import system

"""
MEJORAS:
1.Cuando termine la ronda preguntar si quiere las mismas categorias o cambiarlas
2.Que solo permita usar strings en las categorias
3.Sumar los puntos de cada ronda
4.Que de un historial de los puntos por ronda
5.Si se da un numero mayor a la opciones del menu no de error
6.Solo preguntar los puntos de las rondas contestadas para evitar trampas
7.Que solo se puedan poner 25, 50 o 100 puntos en las categorias para evitar trampas
"""

#Lista de las categorías que debemos adivinar en el juego
categorias = {}
letras = "abcdefghijklmnopqrstuvwxyz"
puntosTotales = 0
contadorRondas = 0
historial = []

print("\n---¡Bienvenido al asistente del juego Basta!---")
print("\n°°°Configura las categorías de tu juego Basta°°°")
contadorCategoria = 1
while True:
    categoria = input("Ingresa categoría (deja vació para salir): ")
    if categoria == "":
        break
    #Agregaamos la mejora para que solo acepte strings
    if categoria.isalpha():
        categorias[contadorCategoria] = categoria.capitalize()
        contadorCategoria += 1
    else:
        print("Solo se permiten letras, intenta nuevamente ")

sleep(2)
system("cls")

while True:
    contadorRondas += 1
    #Elegir una letra random del abecedario
    letra = choice(letras)
    letras = letras.replace(letra,"")
    print(f"\n¡Comienza la ronda {contadorRondas}, con la letra: {letra.upper()}!")
    valoresCategorias = categorias.values()
    print("Categorías: ", ", ".join(map(str, valoresCategorias)))

    print("Pensando...")
    sleep(3)

    palabras = {} #Diccionario para almacenar las palabras que ingrese el usuario por categoría
    """for categoria in categorias:
        palabra = input(f"\nCon la letra {letra.upper()}, introduce {categoria}: ")
        palabras[categoria] = palabra
    """
    #aqui agregamos la mejora para que el usuario solo pueda ingresar las opciones que existen en el menu
    while True:
        for llave, valor in categorias.items():
            print(f"{llave}. {valor.capitalize()}")
        categoriaSeleccionada = input("\nSelecciona categoria (-1 para salir): ")
        #aqui agregamos la mejora para que el usuario solo pueda ingresar las opciones que existen en el menu
        if categoriaSeleccionada == "-1":#para salir
            break

        if categoriaSeleccionada == "":#si deja vacio no de error
            continue

        if not categoriaSeleccionada.isdigit():#validar que no sea letra
            print("Opcion invalida solo se aceptan numeros")
            continue

        numero = int(categoriaSeleccionada)
        if numero not in categorias:#valida que el numero este dentro del menu usando la variable numero
            print("Este numero no corresponde a ninguno del menu, intenta de nuevo")
            continue
        palabra = input(f"{categorias[numero]} con la letra {letra.upper()}: ")
        palabras[categorias[numero]]= palabra.capitalize()

    print("\n--Tus entradas fueron--")
    for categoria, palabra in palabras.items():
        print(f"{categoria} --> {palabra.capitalize()}")

    sleep(3)

    #aqui ingresamos la mejora para que solo se puedan sumar 25, 50 o 100 puntos y solo pida el valor de las categorias contestadas
    print("\n--Ingresa tus puntos por categoría--")
    puntosRonda = 0
    for categoria, palabra in palabras.items() : #cambiamos a categoria, palabra para recorrer solo las que si se contestaron
        while True:
            puntosCategoria = input(f"Puntos obtenidos en {categoria} ({palabra}: )")
            if puntosCategoria == "":# aqui validamos que no este vacio
                puntosCategoria = 0
                break
            elif puntosCategoria.isnumeric():#validamos que sea un numero
                puntosCategoria = int(puntosCategoria)
                if puntosCategoria in [25,50,100]:#validamos que solo sean 25, 50 o 100 puntos
                    puntosRonda += puntosCategoria
                    break
                else:
                    print("Solo puedes ingresar 25, 50 o 100 puntos")
            else:
                print("Ingresa un numero valido 25, 50 o 100")
                    
    print(f"\nPuntos Ronda: {puntosRonda}")
    puntosTotales += puntosRonda

    sleep(5)
    system("cls") #Windows system(cls)

    continuar = input("\n¿Quieres seguir jugando? (s/n)")
    if continuar.lower() != "s":
        break
    
    #agregamos la mejora de las categorias
    cambiarCategorias = input("¿Quieres cambiar las categorias? (s/n) ")
    if cambiarCategorias.lower() == "s":
        categorias = {} #borramos el diccionario para crear uno nuevo

    #reutilizamos la estructura que ya teniamos para mantenerla en el ciclo de rondas
        print("\n°°°Configura las categorías de tu juego Basta°°°")
        contadorCategoria = 1
        while True:
            categoria = input("Ingresa categoría (deja vació para salir): ")
            if categoria == "":
                break
            #Agregaamos la mejora para que solo acepte strings
            if categoria.isalpha():
                categorias[contadorCategoria] = categoria.capitalize()
                contadorCategoria += 1
            else:
                print("Solo se permiten letras, intenta nuevamente ")

    sleep(2)
    system("cls")

#Aqui aplicamos la mejora para que se genere un historial de rondas
print("\n°°°Historial de rondas°°°")
contador = 1
for puntos in historial:
    print(f"Ronda {contador}: {puntos} puntos")
    contador += 1

print(f"\nPuntuacion final: , {puntosTotales} puntos")
print("Adios")