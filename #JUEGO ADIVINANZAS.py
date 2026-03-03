#JUEGO ADIVINANZAS

import random

NumeroSecreto = random.randint(1,101)
cant_intentos = 0
max_intentos = 5
adivinado = False

print("Bienvenido al juego de adivinanzas! Trata de adivinar el número con pequeñas pistas!")

while not adivinado:
    if not cant_intentos < max_intentos:
        print('Perdiste!!!)')
        break
    
    numero = int(input("Elige un numero del 1 al 100: "))


    if numero == NumeroSecreto:
        print("Felicidades! Ganaste")
        adivinado = True
    elif numero < NumeroSecreto:
        print("Tu numero es menor que el numero secreto")
    else:
        print("Tu numero es mayor que el numero secreto")

    cant_intentos += 1

