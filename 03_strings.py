# ----------------------------------------------------------------------------------------------------
# STRINGS
# ----------------------------------------------------------------------------------------------------

my_new_line_string = "Este es un String \ncon salto de línea"
print(my_new_line_string)

my_tab_string = "\tEste es un String con tabulación"
print(my_tab_string)

my_scape_string = "\\tEste es un String \\n escapado"
print(my_scape_string)

# Formateo de strings

name, surname, age = "Brais", "Moure", 35

print("Mi nombre es {} {} y mi edad es {}".format(name, surname, age))
print("Mi nombre es %s %s y mi edad es %d" %(name, surname, age))
print("Mi nombre es " + name + " " + surname + " y mi edad es " + str(age))
print(f"Mi nombre es {name} {surname} y mi edad es {age}") # Manera más óptima

# Desempaquetado de caracteres

language = "Python"
a, b, c, d, e, f = language
print(a) # Devuelve P
print(e) # Devuelve O

# División

language_slice = language[1:3] # Devuelve de la posición 1 (2 letra) hasta la posición 3 (sin contar la tres) => Posición 1 y 2
print(language_slice) # Devuelve yt => P = 0, Y = 1, T = 2, H = 3, O = 4, N = 5

language_slice = language[1:] # Devuelve todo desde la posición 1
print(language_slice) # Devuelve Ython => P = 0, Y = 1, T = 2, H = 3, O = 4, N = 5

# Reverse

reversed_language = language [::-1]
print(reversed_language) # Devuelve nohtyP

# Funciones del sistema

print(language.capitalize()) # Devuelve Python
print(language.upper()) # Devuelve PYTHON
print(language.count("t")) # Devuelve 1
print("1".isnumeric()) # Devuelve True
print(language.lower()) # Devuelve python
print(language.upper().isupper()) # Devuelve true
