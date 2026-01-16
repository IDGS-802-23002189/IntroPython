numero = int(input("ingresa el numero de la tabla: "))
limite = int(input("hasta que numero?: "))

for i in range(1, limite + 1):
    print(numero, "x", i, "=", numero * i)

