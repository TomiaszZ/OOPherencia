'''

Crea una clase Empleado con propiedades nombre, salario y cargo. 
Deriva clases como Gerente y EmpleadoTemporal, 
añadiendo un método en cada una que calcule el aumento de salario basado en ciertos criterios.

'''

class Empleado():
    def __init__(self, nombre, salario, cargo):
        self.nombre = nombre
        self.salario = salario
        self.cargo = cargo
    
    def mostrarDatos(self):
        print(f"{self.nombre}:")
        print(f"> {self.cargo}:")
        print(f"> {self.salario}:")


class Gerente(Empleado):
    def CalcularAumento(self):
        return self.salario * 1.70
    
class EmpleadoTemporal(Empleado):
    def CalcularAumento(self):
        return self.salario * 1.20
        
        