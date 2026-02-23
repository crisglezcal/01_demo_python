# ----------------------------------------------------------------------------------------------------
# EXCEPCIONES (MANEJO DE ERRORES)
# ----------------------------------------------------------------------------------------------------

numberOne = 5
numberTwo = 1
numberTwo = "1"

# try-except (si hay "try", tiene que ir seguido de "except")
try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")
except:
    # Se ejecuta si se produce una excepción
    print("Se ha producido un error")

# try-except-else
try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")
except:
    print("Se ha producido un error")
else:
    # Se ejecuta si no se produce una excepción
    print("La ejecución continúa correctamente")

# try-except-else-finally ("else" y "finally" es opcional)
try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")
except:
    print("Se ha producido un error")
else:
    # Se ejecuta si no se produce una excepción
    print("La ejecución continúa correctamente")
finally:
    # Se ejecuta siempre
    print("La ejecución continúa")

# Captura de excepciones por tipo
try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")
except ValueError:
    # Se ejecuta si se produce una excepción
    print("Se ha producido un ValueError")
except TypeError:
    # Se ejecuta si se produce una excepción
    print("Se ha producido un TypeError")

# Captura de la información de la excepción
try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")
except ValueError as error:
    # Se ejecuta si se produce una excepción
    print(error) # TypeError: unsupported operand type(s) for +: 'int' and 'str'