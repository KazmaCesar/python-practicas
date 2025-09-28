class MiClase:
    variable_clase = "Soy una variable de clase"

    def __init__(self): #investigacion de como funciona el self
        self.variable_instancia = "Soy una variable de instancia"


print(MiClase.variable_clase)  # Acceso a la variable de clase sin instanciar
obj = MiClase()
print(obj.variable_instancia)  # Acceso a la variable de instancia a través del objeto

