#from datoss import bebida_dia
# Cafeteria de una compra sencilla

# Colores ANSI
ROJO = "\033[91m"
VERDE = "\033[92m"
AMARILLO = "\033[93m"
AZUL = "\033[94m"
MAGENTA = "\033[95m"
CIAN = "\033[96m"
BLANCO = "\033[97m"

RESET = "\033[0m"

#En una cafetería venden:
#    • café = 4000
#    • té = 3500
#    • jugo = 5000
#Pide al usuario qué bebida quiere y cuántas unidades desea comprar.
# Luego muestra el total a pagar.
#Practica: condicionales, variables, multiplicación.
#print("----------------------BIENVENIDO A NUESTRA TIENDA-------------------")
#print(AMARILLO+"1. Pedir Te\n2. Pedir Jugo\n3. Pedir Cafe\n4. Salir"+RESET)

#te = 3500
#jugo = 5000
#cafe = 4000

#pedir_bebida = int(input(AZUL+"Mi estimado, ¿Que bebida desea ordenar? : "+RESET))

#if pedir_bebida == 1:
#     print(VERDE+"Su Te tiene un valor de: $", te)
#elif pedir_bebida == 2:
#     print(VERDE+"Su Jugo tiene un valor de: $", jugo)
#elif pedir_bebida == 3:
#     print(VERDE+"Su Cafe tiene un valor de: $", cafe)
#elif pedir_bebida == 4:
#     print("Gracias por visitarnos.")
#else:
#     print(ROJO+"Opción no válida. ¡Por favor, escoja una de las opciones del menú!."+RESET)

####### ******************************--------------------------------******************************

#4. Cine: entrada según edad

#El precio de la entrada cambia así:
#    • niños menores de 12 → 8000
#    • adultos de 12 a 59 → 12000
#    • mayores de 60 → 9000
#Pide la edad del cliente y muestra cuánto debe pagar.
#Practica: condicionales.

####### ******************************--------------------------------*******************************

#print(VERDE+"---------------------------BIENVENIDO A NUESTRO CINE---------------------"+RESET)

#nombre_usuario = input("Por favor ingrese su nombre para continuar: ")
#precio_entrada = int(input(AZUL+"Ingrese su edad: "+RESET))

#if precio_entrada <= 12:
#    print(VERDE+f"{nombre_usuario} Su boleto de entrada cuesta $ 8000"+RESET)
#elif 12 <= precio_entrada <= 59:
#    print(VERDE+f"{nombre_usuario} Su boleto de entrada cuesta $ 12000"+RESET)
#elif precio_entrada >=60:
#    print(VERDE+f"{nombre_usuario} Su boleto de entrada cuesta $ 9000"+RESET)
#else:
#    print(ROJO+"Eliga una opcion valida para continuar"+RESET)

####### ******************************--------------------------------*******************************

# 5. Tienda de mascotas: alimento por tipo de animal

#Pide el tipo de mascota:
#    • perro
#    • gato
#    • conejo
#Luego muestra una recomendación de alimento según el animal.
#Practica: comparaciones con texto.

print("--------------------------BIENVENIDO A LA VETERINARIA-------------------")
print("1. Servicio de alimentacion")
print("2. Servicio de cuidado")
print("¿Cual de nuestros servicios desea consultar?")

servicio = input("Ingrese el servicio que desea:")
