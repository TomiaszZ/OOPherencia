'''
Diseña una jerarquía de clases que incluya Persona y clases derivadas como Estudiante y Profesor. 
Implementa métodos para asignar roles y mostrar información específica de cada rol, junto con un método 
en la clase base para mostrar información personal.

'''

class Persona():
    def __init__(self, nombre, apellido, DNI):
        self.nombre = nombre
        self.apellido = apellido
        self.DNI = DNI
        self.rol = "None"
    
    def AsignarRol(self, nuevoRol):
        self.rol = nuevoRol
    
    def MostrarInfo(self):
        print("> Nombre")
        print(f"{self.nombre} {self.apellido}")
        print("> DNI")
        print(f"{self.DNI}")
        print("> ROL")
        print(f"{self.rol}")
    
class Estudiante(Persona):
    def __init__(self, nombre, apellido, DNI):
        super().__init__(nombre, apellido, DNI)
        self.AsignarRol("Estudiante")
    
    def MostrarRol(self):
        print("ROLE INFO")
        print(f"{self.rol}")
        
class Profesor(Persona):
    def __init__(self, nombre, apellido, DNI):
        super().__init__(nombre, apellido, DNI)
        self.AsignarRol("Profesor")

    
    def MostrarRol(self):
        print("ROLE INFO")
        print(f"{self.rol}")
        
        