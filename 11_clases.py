# ----------------------------------------------------------------------------------------------------
# CLASES
# ----------------------------------------------------------------------------------------------------

# Clase vacía (no tiene atributos ni métodos):
class MyEmptyPerson:
    pass  # pass significa "no hacer nada", se usa cuando la clase está vacía
# Imprime la referencia de la clase (no crea un objeto)
print(MyEmptyPerson)
# Aquí sí estamos creando una instancia (objeto) de la clase
print(MyEmptyPerson())

# Clase con constructor:
class Person:
    # El constructor se ejecuta automáticamente al crear el objeto
    def __init__(self, name, surname): # "self" representa la instancia que se está creando
        # Guardamos los valores en atributos del objeto
        self.name = name
        self.surname = surname
# Creamos una instancia de la clase Person
my_person = Person("Brais", "Moure")
# Accedemos al atributo "name" del objeto y lo mostramos
print(my_person.name)

# Clase con constructor (definido dentro de la clase, no por parámetro):
class SecondPerson:
    # El constructor se ejecuta automáticamente al crear el objeto
    def __init__(self): # "self" representa la instancia que se está creando
        # Guardamos los valores del objeto
        self.name = "Brais"
        self.surname = "Moure"
# Creamos una instancia de la clase SecondPerson
my_person = SecondPerson()
# Accedemos al atributo "name" del objeto y al atributo "surname" y lo mostramos concatenado
print(f"{my_person.name} {my_person.surname}")

# Clase con constructor (definido dentro de la clase, no por parámetro):
class ThirdPerson:
    # El constructor se ejecuta automáticamente al crear el objeto
    def __init__(self, name, surname, alias = "Sin alias"): # "self" representa la instancia que se está creando
        # Guardamos los valores del objeto
        self.full_name = f"{name} {surname} {alias}"
    def walk(self):
        print(f"{self.full_name} está caminando")
# Creamos una instancia de la clase ThirdsPerson
my_person = ThirdPerson("Brais", "Moure")
# Accede al nombre completo
print(my_person.full_name)
# Función "walk"
my_person.walk() # Devuelve "Brais Moure está caminando"

my_other_person = ThirdPerson("Brais", "Moure", "MoureDev")
print(my_other_person.full_name)
my_other_person.walk()
my_other_person.full_name = "Héctor de León (El Loco de los perros)"
print(my_other_person.full_name) # Modifica full_name y devuelve "Héctor de León (El Loco de los perros)" => El constructor de clase NO es inmutable
