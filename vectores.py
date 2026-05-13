# Lista de nombres
nombres = ["Ana", "Luis", "Maria", "Sofia", "Carlos"]


# Mostrar cada nombre usando un ciclo 
for nombre in nombres: 
    print (nombre) 
 
#Vector de 7 notas 
notas = []

#ingreso de datos 
for i in range(7):

    nota = float (input(f"ingrese la nota {i+1}: "))
    notas.append(nota)

# Inicializar valores
mayor = notas[0]
menor = notas[0]
suma = 0

# Procesar datos 
for nota in notas:
    suma += nota 

    if nota > mayor:
        mayor = nota 

    if nota < menor:
        menor = nota 

promedio = suma / 7

# Resultados 
print("nota mayor:", mayor)
print("nota menor:", menor)
print("promedoio", promedio)
##########################################################################################################################

#Crear un vetor de 10 numeros enteros 
vector = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

vector[4] = 99

print("vector modificado:")
print(vector)

###########################################################################

edades = []
print ("Ingresa 5 edades")

for i in range(5):
    edad = int (input(f"Edad {i+1}: "))
    edades.append(edad)


print("Edades mayores o iguales a 18 años")
for edad in edades:
    if edad >= 18:
        print(f"edad: {edad}")

##############################################################################

nombres = ["Ana", "Luis", "Maria", "Sofia", "Carlos"]
del nombres[2]

print("Lista de nombres sin el tercero")
print(nombres)
print("_" * 20)

notas = []
for i in range(5):
    nota = float (input(f"ingrese la nota {i+1}: "))
    notas.append(nota)

mayor = notas[0]
menor = notas[0]
suma = 0
for nota in notas:
    suma += nota 

    if nota > mayor:
        mayor = nota 

    if nota < menor:
        menor = nota
promedio = suma / 7

#resultados 
print("Resultados de notas")
print("nota mayor:", mayor)
print("nota menor:", menor)
print("promedio", promedio)

