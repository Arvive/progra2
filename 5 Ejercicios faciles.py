#1 Par o impar: pide un número y muestra si es par o impar.
numero = int(input("Escribe un numero "))
if numero % 2 == 0 :
   print("El numero es par")
else:
    print("Numero es impar")

#2 Mayor de dos números: pide dos números y muestra cuál es mayor o si son iguales.
numero_1=int(input("Escribe el primer numero"))
numero_2=int(input("Escribe el segundo numero"))

if numero_1 > numero_2 :
    print("Numero 1 mayor")
elif numero_1 < numero_2 :
    print("Numero 2 mayor")
else:
    print("Son iguales")

#3 Descuento en tienda

precio = 150
porcentaje = 0.20
precio_final= precio*(1-porcentaje)

print(precio_final)

# 4 Edad y categoría: pide la edad y muestra si es niño, adolescente, adulto o adulto mayor.

edad = int(input("Escribe tu edad: "))

if edad < 12:
    print("Es un niño")
elif 12 <= edad <= 17:
    print("Es un adolescente")
elif 18 <= edad <= 64:
    print("Es un adulto")
else:
    print("Es un adulto mayor")
    
 #5 Número positivo, negativo o cero: pide un número y dice si es positivo, negativo o cero.
 
numero_estado = 1

if numero_estado > 0:
    print("Numero positivo")
elif numero_estado < 0:
    print ("Numero negativo")
elif numero_estado == 0:
    print ("es 0")
else:
    print("Error")
    