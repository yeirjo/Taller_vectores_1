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
