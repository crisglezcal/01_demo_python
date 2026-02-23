# ----------------------------------------------------------------------------------------------------
# SETS
# ----------------------------------------------------------------------------------------------------

my_set = set()
my_other_set = {}

print(type(my_set)) # <class 'set'>
print(type(my_other_set)) # <class 'dict'> => Inicialmente es un diccionario (set vacío)

my_other_set = {"Brais", "Moure", 35}
print(type(my_other_set)) # <class 'set'>

print(len(my_other_set))

my_other_set.add("MoureDev") # Un set no es una estructura ordenada, por lo que añade el nuevo elemento en una posición aleatoria y NO admite repetidos
print(my_other_set)

print("Moure" in my_other_set) # ¿"Moure" existe en my_other_set? True
print("Mouri" in my_other_set) # ¿"Mouri" existe en my_other_set? False

my_other_set.clear() # Vacía el set
print(len(my_other_set))

# del my_other_set # Borra el set