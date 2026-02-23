# ----------------------------------------------------------------------------------------------------
# FUNCIONES
# ----------------------------------------------------------------------------------------------------

# Función simple
def my_function (): # Declaración de la función
    print("Esto es una función")

my_function() # Llamada a la función para poder ejecutarla

# Función que recibe parámetros
def sum_two_values(first_number, second_number): # Valores pasados por parámetro
    print(first_number + second_number)

sum_two_values(5, 7) # Devuelve 5 + 7 = 12

# Función con return 
def sum_two_values_with_return (first_value, second_value):
    return first_value + second_value

my_result = sum_two_values_with_return(10, 5)
print(my_result) # Devuelve 10 + 5 = 15

# Función con return
def sum_two_values_with_return (first_value, second_value):
    my_sum = first_value + second_value
    return my_sum
print(sum_two_values_with_return(5, 3))


def print_name(name, surname):
    print(f"{name} {surname}")
print_name(surname = "Moure", name = "Brais")

def print_name_with_default(name, surname, alias ="Sin alias"): # Si no se rellena "alias", por defecto muestra "Sin alias"
    print(f"{name} {surname} {alias}")
print_name_with_default("Brais", "Moure") # Devuelve Brais Moure Sin alias
print_name_with_default("Brais", "Moure", "MoureDev") # Devuelve Brais Moure MoureDev

def print_texts(*texts): # *text = De este tipo de dato le puedo pasar los que quiera (parámetro dinámico)
    for text in texts:
        print(text) 

print_texts("Hola", "Python", "MoureDev") # ('Hola', 'Python', 'MoureDev')
print_texts("Hola") # ('Hola',)

def print_upper_texts(*texts): # *text = De este tipo de dato le puedo pasar los que quiera (parámetro dinámico)
    for text in texts:
        print(text.upper())

print_upper_texts("Hola", "Python", "MoureDev") 