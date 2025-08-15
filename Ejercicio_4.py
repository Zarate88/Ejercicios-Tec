#TEC_Minuto de Dios
#Autor: DIEGO ZARATE PINEDA
#Ejercicio 4: Imprimir en pantalla los nombres de los estudiantes ingresados por teclado con sus respectivas edades
#_____________________________________________________________________________
# Ejercicio 4: Mostrar nombres y edades de estudiantes

# Pedir cantidad de estudiantes
cantidad = int(input("Ingrese la cantidad de estudiantes: "))

# Lista para guardar los datos (nombre, edad)
estudiantes = []

# Ingreso de datos
for i in range(cantidad):
    nombre = input(f"Ingrese el nombre del estudiante {i+1}: ")
    edad = int(input(f"Ingrese la edad de {nombre}: "))
    estudiantes.append((nombre, edad))  # Guardar como tupla (nombre, edad)
    print(estudiantes)
# Mostrar datos
print("\nLista de estudiantes y sus edades:")
for nombre, edad in estudiantes:
    print(f"{nombre} - {edad} años")
