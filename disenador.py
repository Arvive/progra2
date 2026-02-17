from empleado import Empleado

class Disenador (Empleado):    
    def __init__(self,nombre, id, salario_base,proyectos_disenados):
        super().__init__(nombre,id,salario_base)
        self.proyectos_disenados = proyectos_disenados   
        
    def mostrar_informacion(self):
        informacion_empleado = super().mostrar_informacion()
        informacion_disenador = f" -Proyectos_disenados:{self.proyectos_disenados}"
        return informacion_empleado + informacion_disenador
    
    def calcular_salario(self):
        bono_por_proyecto = 150
        salario = self.salario_base+(self.proyectos_disenados*bono_por_proyecto)
        return salario