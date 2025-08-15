#TEC_Minuto de Dios
#Autor: DIEGO ZARATE PINEDA
#Taller de Operaciones de vectores y matrices

#Ejercicio 2: Hallar el promedio de las notas de un estudiante ingresando las notas por teclado y la cantidad de notas
#________________________________________________________________
# Ejercicio: Calcular el promedio de notas de un estudiante

# Pedir la cantidad de notas
cantidad = int(input("Ingrese la cantidad de notas: "))

# Lista para almacenar las notas
notas = []

# Bucle para pedir cada nota
for i in range(cantidad):
    nota = float(input(f"Ingrese la nota {i+1}: "))
    notas.append(nota)

# Calcular el promedio
promedio = sum(notas) / cantidad

# Mostrar resultado
print(f"\nEl promedio de las notas es: {promedio:.2f}")
