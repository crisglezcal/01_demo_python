# ----------------------------------------------------------------------------------------------------
# BUCLES/LOOPS/CICLOS
# ----------------------------------------------------------------------------------------------------

# Bucle While (Itera y se repite mientras se cumpla la condición)

my_condition = 0

while my_condition < 10:
    print(my_condition)
    my_condition += 2
else: # Opcional
    print("Mi condición es mayor o igual que 10")
print("La ejecución continúa")

# Valor inicial de la variable
my_condition = 10
# Mientras my_condition sea menor que 20, el bucle se repetirá
while my_condition < 20:
    # En cada vuelta sumamos 1 a la variable
    my_condition += 1
    # Comprobamos si el valor actual es 15
    if my_condition == 15:
        # Si es 15, mostramos este mensaje
        print("Mi condición es 15")
        # break detiene inmediatamente el bucle
        break  
    # Estas líneas se ejecutan mientras no sea 15
    print("Se detiene la ejecución")
    # Mostramos el valor actual de la variable
    print(my_condition)
# Esta línea se ejecuta cuando el bucle termina
print("La ejecución continúa")

# Bucle For (Itera un listado de elementos: se repite tantas veces como elementos tengamos iterables)

my_list = [35, 24, 62, 52, 30, 30, 17]

for element in my_list:
    print(element)

my_tuple = (35, 1.77, "Brais", "Moure")
for element in my_tuple:
    print(element) 

my_set = {"Brais", "Moure", 35}
for element in my_set:
    print(element)

my_dict = {"Nombre":"Brais", "Apellido":"Moure", "Edad":35, 1:"Python"}
for element in my_dict:
    print(element) # Imprime las keys, no values = Nombre, Apellido, Edad y 1
    if element == "Edad":
        break # Para al encontrar la key "Edad", dejando sin imprimir "1" y los siguientes print
    print("Se ejecuta")
else:
    print("El bucle for para diccionario ha finalizado")