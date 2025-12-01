from random import choice

#creamos una lista para las palabras que el usuario debe adivinar
palabras = ["Balon","Perro","Gato","Hamburguesa","Pizza","Esternocleidomastoideo","Elefante","Guitarra","Computadora"]

#Seleccionamos una letra de forma aleatoria
palabraSecreta = choice(palabras)
#inicializamos una variable para las vidas
vidas = 3

#definimos una lista para las palabras adivinadas
palabraAdivinada = ["_"]* len(palabraSecreta)#usamos len() para que multplique los guiones por el numero de elemntos que tiene la palabra

#ciclo que controle las vidas y las letras ingresadas
while vidas > 0 and "_" in palabraAdivinada:
    #imprimimos la palabra reemplazada por guiones y usamos .join() para separar los guiones con espacios
    print("Palabra :", " ".join(palabraAdivinada))

    #le pedimos al usuario que adivine una letra
    letra = input("Ingrese una letra: ")
    #verificamos que este la letra con un if
    if letra in palabraSecreta:
        #Actualizamos la lista con la letra descubierta
        for i in range(len(palabraSecreta)):
            #
            if palabraSecreta[i] == letra :
                palabraAdivinada[i] = letra
        print("Letra adivinada :) ")

    else:
        vidas -= 1
        print("Palabra incorrecta vuelve a intentar, vidas :", vidas )
if "_" not in palabraAdivinada:
    print("Lo lograste la palabra secreta es : ", palabraSecreta)
else:
    print("Te has quedado sin vidas, la palabra secreta era: ", palabraSecreta)