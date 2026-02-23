# ----------------------------------------------------------------------------------------------------
# LISTAS
# ----------------------------------------------------------------------------------------------------

# Conjunto de valores mutables (SI se puede modificar)

# Formas de definir las listas:
my_list = list()
my_other_list = []

print(len(my_list))

my_list =[35, 24, 62, 52, 30, 30, 17]

print(my_list)
print(len(my_list))

my_other_list = [35, 1.77, "Brais", "Moure"]
print(type(my_other_list))
print(my_other_list[0])
print(my_list.count(30)) # Retorna el número de ocurrencias de un valor

age, height, name, surname = my_other_list
print(name)

name, height, age, surname = my_other_list[2], my_other_list[1], my_other_list[0], my_other_list[3]
print(age)

print(my_list + my_other_list)

# my_list = "Hola Python"
# print(my_list)
# print(type(my_list))

my_other_list.append("MoureDev") # Añade al final en elemento que se pasa por parámetro = [35, 1.77, 'Brais', 'Moure', 'MoureDev']
print(my_other_list)

my_other_list.insert(1, "Azul") # Inserta en la posición 1 el elemento que se pasa por parámetro = [35, 'Azul', 1.77, 'Brais', 'Moure', 'MoureDev']
print(my_other_list)

my_other_list.remove("Azul") # Borra el elemento que se pasa por parámetro
print(my_other_list)

my_list.pop() # Borra el último elemento de la lista por defecto
print(my_list)
print(my_list.pop()) # Devuelve el elemento borrado

my_pop_element = my_list.pop(2) # Guardar el elemento borrado en una variable
print(my_pop_element)
print(my_list)

del my_list[2] # Borra el elemento del índice que se pasa por parámetro
print(my_list)

my_new_list = my_list.copy() # Crea una copia de una lista

my_list.clear # Vacía por completo una colección
print(my_list)
print(my_new_list)

my_new_list.reverse() # Invierte el orden de la lista
print(my_new_list)

my_new_list.sort() # Ordena por defecto en orden alfabético o de mayor a menor (puede ordenar de otras formas dando las instrucciones por parámetro)
print(my_new_list)

print(my_new_list[1:2]) # Sublistas