# ----------------------------------------------------------------------------------------------------
# OPERADORES ARITMÉTICOS
# ----------------------------------------------------------------------------------------------------

print(3 + 4)
print(3 - 4)
print(3 * 4)
print(3 / 4)
print(10 % 2) # Resto
print(10 // 3) # División aproximada a un número entero
print(2 ** 3) # Exponente

print("Hola" * (2**3)) # HolaHolaHolaHolaHolaHolaHolaHola

# ----------------------------------------------------------------------------------------------------
# OPERADORES DE COMPARACIÓN
# ----------------------------------------------------------------------------------------------------

# Devuelve True o False
print(3 > 4)
print(3 < 4)
print(3 <= 4)
print(3 >= 4)
print(3 == 4)
print(3 != 4)

# Devuelve True o False (no por la cantidad de caracteres, es una ordenación alfabética por ASCII)
print ("Hola" > "Python")
print ("Hola" < "Python")
print ("Hola" >= "Python")
print ("Hola" <= "Python")
print ("Hola" == "Python")
print ("Hola" != "Python")

# ----------------------------------------------------------------------------------------------------
# OPERADORES DE LÓGICOS
# ----------------------------------------------------------------------------------------------------

# Lógica booleana:
    # False + False = False
    # False + True = False
    # True + True = True 

print(3 > 4 and "Hola" > "Python")
print(3 > 4 or "Hola" > "Python")
print(3 < 4 or "Hola" < "Python")
print(3 < 4 or ("Hola" > "Python" and 4 == 4))
print(not(3 > 4)) # Imprime True porque 3 no es mayor que 4 (eso es False) y not invierte ese resultado a True



