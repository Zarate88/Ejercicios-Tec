#TEC_Minuto de Dios
#Autor: DIEGO ZARATE PINEDA

#Taller de Operaciones de vectores y matrices

#Ejercicio 3: Hallar el promedio de las notas de un estudiante ingresando las notas por teclado y la cantidad de notas, si las notas son con decimales.
#________________________________________________________________
# Ejercicio 3: Calcular el promedio de notas decimales

# Pedir cantidad de notas
cantidad = int(input("Ingrese la cantidad de notas: "))

# Lista para guardar las notas
notas = []

# Ingresar las notas (permitiendo decimales)
for i in range(cantidad):
    nota = float(input(f"Ingrese la nota {i+1} (puede tener decimales): "))
    notas.append(nota)

# Calcular promedio
promedio = sum(notas) / cantidad

# Mostrar resultado con dos decimales
print(f"\nEl promedio de las notas es: {promedio:.2f}")
