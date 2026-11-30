numero = 7
prueba = input("Prueba un número")
while prueba != 7:
    if prueba < 7:
        print("Muy bajo")
    else:
        print("Muy alto")
        prueba = int(input("Prueba otra vez "))
    print("¡Acertaste!")
    