from empleado import Empleado

class Administrador (Empleado):
    
    def __init__(self, nombre, id, salario_base, equipos_supervisados):
        super().__init__(nombre, id, salario_base)
        self.equipos_supervisados = equipos_supervisados
        
    def mostrar_informacion(self):
        informacion_empleado = super().mostrar_informacion()
        informacion_administrador = f" -Equipos supervisados:{self.equipos_supervisados}"
        return informacion_empleado + informacion_administrador
    
    def calcular_salario(self):
        bono_por_equipo = 75
        salario = self.salario_base + (self.equipos_supervisados*bono_por_equipo)
        return salario