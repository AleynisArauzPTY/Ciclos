opcion = ""
while opcion != "salir":
    opcion = input("Escribe hola o salir")
    if opcion == "hola":
        print("¡Buenos días!")
    elif opcion != "salir":
        print("Opción no valida")
    print("Hasta luego")