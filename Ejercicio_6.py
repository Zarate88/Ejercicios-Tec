#TEC_Minuto de Dios
#Autor: DIEGO ZARATE PINEDA

# Ejercicio 6: Realice una tabla de multiplicación haciendo uso de vectores y matrices, agrupando los números a multiplicar en una matriz y los resultados en otra matriz.

# Pedir dimensiones de las matrices
# Ejercicio 6: Tabla de multiplicación usando vectores y matrices

# Pedir hasta qué número generar la tabla
n = int(input("Ingrese hasta qué número desea la tabla de multiplicar: "))

# Matriz para guardar los pares de números a multiplicar
pares = []
# Matriz para guardar los resultados
resultados = []

# Llenar las matrices
for i in range(1, n + 1):
    fila_pares = []
    fila_resultados = []
    for j in range(1, n + 1):
        fila_pares.append((i, j))          # Guardar el par (i, j)
        fila_resultados.append(i * j)      # Guardar el resultado
    pares.append(fila_pares)
    resultados.append(fila_resultados)

# Mostrar la matriz de pares
print("\nMatriz de pares (números a multiplicar):")
for fila in pares:
    print(fila)

# Mostrar la matriz de resultados
print("\nMatriz de resultados (tabla de multiplicación):")
for fila in resultados:
    print(fila)
