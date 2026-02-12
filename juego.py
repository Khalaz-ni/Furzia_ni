import random

numero_secreto = random.randint(1, 10)
intento = 2
print("Adivina el numero entre 1 y 10")


while intento != numero_secreto:
    intento = int(input("Tu intento: "))
    if intento < numero_secreto:
        print("Demasiado bajo")
    elif intento > numero_secreto:
        print("Demasiado alto")
    else:
        print("Correcto!")