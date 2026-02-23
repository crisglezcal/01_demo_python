# ----------------------------------------------------------------------------------------------------
# TUPLAS
# ----------------------------------------------------------------------------------------------------

# Conjunto de valores inmutables (NO se puede modificar)

# Formas de definir las tuplas:
my_tuple = tuple()
my_other_tuple = ()

my_tuple = (35, 1.77, "Brais", "Moure")
my_other_tuple = (35, 60, 30)

print(my_tuple)
print(type(my_tuple)) # <class 'tuple'>
print(my_tuple[0])

print(my_tuple.count("Brais")) # Retorna el número de ocurrencias de un valor
print(my_tuple.index("Moure")) # Retorna el índice del elemento que se pasa por parámetro

print(my_tuple + my_other_tuple)
my_sum_tuple = my_tuple + my_other_tuple
print(my_sum_tuple)
