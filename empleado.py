
class Empleado:
    def __init__(self,nombre, id, salario_base):
        self.nombre = nombre
        self.id = id
        self.salario_base = salario_base
        
    def mostrar_informacion(self):
        return f"Nombre:{self.nombre} -id:{self.id} -salario base:{self.salario_base}"
    
    def calcular_salario(self):
        return self.salario_base