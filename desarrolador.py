from empleado import Empleado

class Desarrollador(Empleado):
    def __init__(self, nombre, id, salario_base, lenguaje_principal, lineas_codigo):
        super().__init__(nombre, id, salario_base)
        self.lenguaje_principal = lenguaje_principal
        self.lineas_codigo = lineas_codigo

    def mostrar_informacion(self):
        informacion_empleado = super().mostrar_informacion()
        informacion_desarrollador = f" -Lenguaje principal:{self.lenguaje_principal} - Lineas codigo:{self.lineas_codigo}"
        return informacion_empleado + informacion_desarrollador

    def calcular_salario(self):
        bono_por_linea = 100
        salario = self.salario_base + (bono_por_linea * self.lineas_codigo)
        return salario
        
       
    
    