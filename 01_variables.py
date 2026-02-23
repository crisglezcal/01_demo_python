# ----------------------------------------------------------------------------------------------------
# VARIABLES
# ----------------------------------------------------------------------------------------------------

my_string_variable = "My String variable"
print(my_string_variable)

my_int_variable = 5
print(my_int_variable)

my_int_to_str_variable = str(my_int_variable) # Transforma el entero en una cadena de texto (ya no se opera como un número)
print(my_int_to_str_variable)
print(type(my_int_to_str_variable)) # <class 'str'>

my_bool_variable = True
print(my_bool_variable)

# Concatenación de variables 
print(my_string_variable, my_int_variable, my_bool_variable) # My String variable 5 True
print("Este es el valor de: ", my_bool_variable)

# str recibe un parámetro
print(my_string_variable, str(my_int_variable), my_bool_variable)

# Funciones del sistema precargadas
print(len(my_int_to_str_variable)) # Cuenta los caracteres

# Variables en una sola línea
name, surname, alias, age = "Brais", "Moure", "MoureDev", 35
print ("Me llamo: ", name, surname, ". Mi edad es: ", age, ". Y mi alias: ", alias)

# Inputs
# first_name = input ("¿Cuál es tu nombre?") #Introduce tu nombre en la terminal
# age = input ("¿Cuántos años tienes?") # Introduces la edad en la terminal
# print(first_name)
# print(age)

# Buena práctica -> Al no haber constantes, cuando se quiere definir una variable que no se quiere que se cambie, se nombra en MAYÚSCULAS