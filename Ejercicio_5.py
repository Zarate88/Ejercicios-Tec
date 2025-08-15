#TEC_Minuto de Dios
#Autor: DIEGO ZARATE PINEDA

# Ejercicio 5: Sumar dos matrices

# Pedir dimensiones de las matrices
filas = int(input("Ingrese el número de filas: "))
columnas = int(input("Ingrese el número de columnas: "))

# Función para leer una matriz desde teclado
def leer_matriz(nombre):
    print(f"\nIngrese los elementos de la {nombre}:")
    matriz = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            valor = float(input(f"Ingrese el valor en posición [{i+1},{j+1}]: "))
            fila.append(valor)
        matriz.append(fila)
    return matriz

# Leer las dos matrices
matriz1 = leer_matriz("primera matriz")
matriz2 = leer_matriz("segunda matriz")

# Sumar las matrices
resultado = []
for i in range(filas):
    fila_suma = []
    for j in range(columnas):
        fila_suma.append(matriz1[i][j] + matriz2[i][j])
    resultado.append(fila_suma)

# Mostrar resultado
print("\nResultado de la suma de matrices:")
for fila in resultado:
    print(fila)
