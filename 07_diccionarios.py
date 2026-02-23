# ----------------------------------------------------------------------------------------------------
# DICCIONARIOS
# ----------------------------------------------------------------------------------------------------

my_dict = dict()
my_other_dict = {}

print(type(my_dict)) # <class 'dict'>
print(type(my_other_dict)) # <class 'dict'>

my_other_dict = {"Nombre":"Brais", "Apellido":"Moure", "Edad":35, 1:"Python"} # Estructura para almacenar datos de tipo relación clave-valor

my_dict = {
    "Nombre":"Brais", 
    "Apellido":"Moure", 
    "Edad":35, 
    "Lenguajes":{"Python", "Swift", "Kotlin"},
    1:1.76
}

print(my_other_dict)
print(my_dict)

print(len(my_other_dict))
print(len(my_dict))

print(my_dict["Nombre"]) # Brais

my_dict["Nombre"] = "Pedro" # Cambiar el valor
print(my_dict["Nombre"]) # Pedro

my_dict["Calle"] = "Calle MoureDev" # Añadir un nuevo valor
print(my_dict)

del my_dict["Calle"] # Eliminar el elemento
print(my_dict)

print("Moure" in my_dict) # False: está buscando por CLAVE, no por valor
print("Apellido" in my_dict) # True

print(my_dict.items()) # Listado de ítems
print(my_dict.keys()) # Listado de keys
print(my_dict.values()) # Listado de valores
