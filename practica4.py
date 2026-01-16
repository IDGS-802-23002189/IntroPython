'''
Docstring for practica4
ingrese 20 numeros repetidos y sin repetir
los almacene en una lista y luego muestre la lista ordenadaa de menor a mayor
que diga cuantos son repetidosy cuantas veces se repitieron
separarlos luego entre pares e impares
'''
numeros = []

for i in range(20):
    num = int(input("Numero: "))
    numeros.append(num)

print("\nNumeros ingresados:")
print(numeros)

numeros.sort()
print("\nLista ordenada de menor a mayor:")
print(numeros)

print("\nNumeros repetidos:")
revisados = []

for num in numeros:
    if num not in revisados:
        cantidad = numeros.count(num)
        if cantidad > 1:
            print(f"El numero {num} se repite {cantidad} veces")
        revisados.append(num)

pares = []
impares = []

for num in numeros:
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

print("\nNumeros pares:")
print(pares)

print("\nNumeros impares:")
print(impares)