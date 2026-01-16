numero = int(input("numero: "))
veces = int(input("multiplicado por: "))

resultado = 0
cadena = ""

for i in range(veces):
    resultado = resultado + numero
    cadena = cadena + str(numero) + "+"

print(cadena, "=", resultado)