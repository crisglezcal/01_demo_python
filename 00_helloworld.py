# ----------------------------------------------------------------------------------------------------
# HOLA MUNDO
# ----------------------------------------------------------------------------------------------------

print("Hola, Python")

'''
Este es un comentario
'''
# ----------------------------------------------------------------------------------------------------
# VARIABLES (NO HAY CONSTANTES)
# ----------------------------------------------------------------------------------------------------

my_string = "Esto es una cadena de texto"
my_string = "Aquí cambio el valor de la cadena de texto"
print(my_string)

# type sirve para consultar el tipo de dato
print(type(my_string)) # class = str (cadena de texto)

my_string = 6 # Tipado dinámico
print (my_string)
print(type(my_string)) # class = int (entero)

my_other_string: str = "Esto es otra cadena de texto"
# my_other_string = 10 # Se cambiaría el tipo igualmente (tipado dinámico)

my_int = 7
my_int = my_int + 4
print(my_int)
print(my_int - 1)
print(my_int)

my_float = 6.5
print(type(6.5)) # class = float (decimal)
print(my_float)
print(my_int + my_float)
# print(my_int + my_float + my_other_string) # TypeError: unsupported operand type(s) for +: 'float' and 'str'

my_bool = True
my_bool = False
print(type(my_bool))
print(my_bool)

# Concatenar cadenas de caracteres
print("El valor de mi entero es " + str(my_int) + " y el de mi bool " + str(my_bool))
# Interpolación de valores en caracteres
print(f"El valor de mi entero es {my_int} y el de mi bool {my_bool}")

# ----------------------------------------------------------------------------------------------------
# LISTAS
# ----------------------------------------------------------------------------------------------------

# Guardar datos en una estructura ordenada (pueden contener repetidos y de distintos tipos de datos)
my_list = [my_other_string, my_int, my_float, my_bool]

print(type(my_list))  # <class 'list'>
my_list.append(my_bool)  # Añadir un elemento al final de la lista
print(my_list)  # Muestra la lista completa
print(my_list[0])  # Acceder al primer elemento (posición 0)
print(my_list[3])  # Acceder al cuarto elemento
# print(my_list[4])  # Esto daría IndexError: list index out of range

# ----------------------------------------------------------------------------------------------------
# DICCIONARIOS
# ----------------------------------------------------------------------------------------------------

# Permiten guardar datos desordenados ("clave": "valor") => la clave debe ser única, pero los valores pueden repetirse
my_dict = {"string": my_other_string, "int": my_int, "float": my_float, "bool": my_bool}

print(type(my_dict))  # <class 'dict'>
print(my_dict)  # Muestra el diccionario completo
print(my_dict["string"])  # Acceder al valor usando su clave

# ----------------------------------------------------------------------------------------------------
# SETS / CONJUNTOS
# ----------------------------------------------------------------------------------------------------

# Permiten guardar elementos únicos y desordenados
my_set = {my_other_string, my_int, my_float, my_bool}

print(type(my_set))  # <class 'set'>
print(my_set)  # Muestra los elementos (sin orden garantizado)

# ----------------------------------------------------------------------------------------------------
# TUPLAS
# ----------------------------------------------------------------------------------------------------

# Permiten guardar elementos ordenados que pueden repetirse (son inmutables, no puedes añadir ni quitar elementos después de crearlas)
my_tuple = (my_other_string, my_int, my_float, my_bool)

print(type(my_tuple))  # <class 'tuple'>
print(my_tuple)  # Muestra los elementos de la tupla

# ----------------------------------------------------------------------------------------------------
# CONDICIONALES
# ----------------------------------------------------------------------------------------------------

# Ejemplo 1 (devuelve "El valor es 11"):
if my_int == 11: # Si my_int es igual a '1' valor...
    print("El valor es 11") # El valor es 11
else: # Si no...
    print("El valor no es 11") # El valor no es 11

# Ejemplo 2 (devuelve "El valor es 11"):
if my_int == 11: # Si my_int es igual a '1' valor...
    print("El valor es 11") # El valor es 11
elif my_int == 12: # Else if...
    print("El valor es 12") # El valor es 12
else: # Si no...
    print("El valor no es 11") # El valor no es 11

# Ejemplo 3 (devuelve "El valor no es 11"):

if my_int == 11 and my_bool == True: # Si my_int es 11 y my_bool es True...
    print("El valor es 11") # El valor es 11
elif my_int == 12: # Else if...
    print("El valor es 12") # El valor es 12
else: # Si no...
    print("El valor no es 11") # El valor no es 11

# Ejemplo 4 (devuelve "El valor es 11"):

if my_int == 11 or my_bool == True: # Si my_int es 11 o my_bool es True...
    print("El valor es 11") # El valor es 11
elif my_int == 12: # Else if...
    print("El valor es 12") # El valor es 12
else: # Si no...
    print("El valor no es 11") # El valor no es 11        

# ----------------------------------------------------------------------------------------------------
# BUCLES (FOR)
# ----------------------------------------------------------------------------------------------------

# Iterando sobre una lista: el bucle for recorre cada elemento de la lista, uno por uno y lo asigna a la variable 'my_item' en cada iteración.
for my_item in my_list:
    print(my_item)  # Imprime el valor actual de la lista

# Iterando sobre un rango de números: 'range(10)' genera los números del 0 al 9 (10 números en total), el bucle for recorre cada número y lo asigna a 'my_item'.
for my_item in range(10):
    print(my_item)  # Imprime números del 0 al 9

# Iterando sobre un diccionario: recorre las claves del diccionario (para obtener los valores, habría que usar my_dict.values())
for my_item in my_dict:
    print(my_item)  # Imprime cada clave del diccionario

# Iterando sobre un set (conjunto): recorre cada elemento sin un orden fijo
for my_item in my_set:
    print(my_item)  # Imprime cada elemento del set (orden no garantizado)

# Iterando sobre una tupla: recorre cada elemento, igual que con listas
for my_item in my_tuple:
    print(my_item)  # Imprime cada elemento de la tupla

# ----------------------------------------------------------------------------------------------------
# FUNCIONES
# ----------------------------------------------------------------------------------------------------

# Ejemplo 1
def my_function():
    print("Esto es una funcion")
my_function() # Llamada a la función

# Ejemplo 2
# Para hacer varias llamadas a la función (en el ejemplo, 10)
for my_item in range(10):
    my_function() # Llama a la función 10 veces

# Ejemplo 3
def my_function_with_return():
    return 10
my_return = my_function_with_return() # Guardamos el return en una variable
print(my_return)

# Ejemplo 4
def my_function_with_return(param): # Esta función necesita recibir un parámetro
    return 10 + param
my_return = my_function_with_return(5) # Guardamos el return en una variable
print(my_return) # Devuelve 15

# ----------------------------------------------------------------------------------------------------
# CLASES
# ----------------------------------------------------------------------------------------------------

# Permiten crear una unidad lógica que combine datos (atributos) y funciones (métodos) para modelar objetos de nuestro programa

# Ejemplo 1: Clase simple con atributo
class MyClass:
    my_name = ""  # Atributo de clase, inicialmente vacío

# Creamos una instancia de la clase
my_class = MyClass()

print(type(my_class))      # Muestra el tipo: <class '__main__.MyClass'>
print(my_class.my_name)    # Accede al atributo my_name → devuelve un string vacío

# Ejemplo 2: Asignando un valor a un atributo después de crear la instancia
class MyClass:
    my_name = ""  # Atributo de clase

my_class = MyClass()         # Creamos una instancia
my_class.my_name = "Brais"   # Asignamos un valor al atributo

print(type(my_class))        # <class '__main__.MyClass'>
print(my_class.my_name)      # Devuelve "Brais"

# Ejemplo 3: Usando el constructor __init__ para inicializar atributos
class MyClass:
    my_name = ""

    # Método constructor
    def __init__(self, my_name):
        # self hace referencia a la instancia actual
        self.my_name = my_name  # Inicializamos el atributo con el valor pasado

my_class = MyClass("Brais")   # Creamos la instancia y le pasamos "Brais"
my_class.my_name = "MoureDev" # Modificamos el atributo después
print(type(my_class))         # <class '__main__.MyClass'>
print(my_class.my_name)       # Devuelve "MoureDev"

# Ejemplo 4: Añadiendo un método a la clase
class MyClass:
    my_name = ""

    def __init__(self, my_name):
        self.my_name = my_name  # Inicializamos el atributo

    # Método de la clase que imprime el nombre
    def print_name(self):
        print(self.my_name)

my_class = MyClass("Brais")  # Creamos la instancia con "Brais"
my_class.print_name()        # Llama al método → imprime "Brais"

my_class.my_name = "MoureDev" # Modificamos el atributo
print(type(my_class))         # <class '__main__.MyClass'>
print(my_class.my_name)       # Devuelve "MoureDev"
