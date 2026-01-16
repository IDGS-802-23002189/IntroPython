while True:
    print("\nMENÚ")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

    opcion = input("Opción: ")

    if opcion == "5":
        print("Programa terminado")
        break
    if opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4":
        print("ERROR")
        continue

    resultado = 0
    contador = 0

    print("escribe los numeros y para terminar usa =)")

    while True:
        entrada = input("numero: ")

        if entrada == "=":
            break

        numero = float(entrada)

        if contador == 0:
            resultado = numero
        else:
            if opcion == "1":
                resultado = resultado + numero
            elif opcion == "2":
                resultado = resultado - numero
            elif opcion == "3":
                resultado = resultado * numero
            elif opcion == "4":
                if numero == 0:
                    print("no se puede dividir")
                    resultado = None
                    break
                resultado = resultado / numero

        contador = contador + 1

    if resultado is not None:
        print("=", resultado)