from desarrolador import Desarrollador
from disenador import Disenador
from administrador import Administrador
from empleado import Empleado

def main():
    
    desarrollador1 = Desarrollador ("Mauricio",123,3000,"Python",50)
    
    print (desarrollador1.mostrar_informacion())
    print (f"Salario Calculado: {desarrollador1.calcular_salario()}\n")
    
    disenador1 = Disenador ("Maria",6546,1500,5)
    print (disenador1.mostrar_informacion())
    print(f"Salario Calculado: {disenador1.calcular_salario()}\n")
    
    administrador1 = Administrador ("Ariana",11732,2000,3)
    print (administrador1.mostrar_informacion())
    print(f"Salario Calculado: {administrador1.calcular_salario()}\n")
    
main()