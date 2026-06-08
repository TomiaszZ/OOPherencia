'''
Crea una clase base Transporte con propiedades de capacidad y velocidad máxima. 
Deriva clases como Avión y Barco, e implementa métodos para calcular el tiempo de viaje basado en la distancia y la velocidad.

'''

class Transporte():
    def __init__(self, nombre, capacidad, velocidadMax):
        self.nombre = nombre
        self.capacidad = capacidad
        self.velocidadMax = velocidadMax
    
    def TiempoViaje(self, distancia):
        pass
    
    def MostrarInfo(self):
        print(f"{self.nombre}")
        print(f"> {self.capacidad} Personas")
        print(f"> {self.velocidadMax} km/h")
        

class Avion(Transporte):
    def __init__(self, nombre, capacidad, velocidadMax):
        super().__init__(nombre, capacidad, velocidadMax)
    
    def TiempoViaje(self, distancia):
        TiempoViaje = distancia / self.velocidad
        return TiempoViaje
        
class Barco(Transporte):
    def __init__(self, nombre, capacidad, velocidadMax):
        super().__init__(nombre, capacidad, velocidadMax)
    
    def TiempoViaje(self, distancia):
        TiempoViaje = distancia / self.velocidad
        return TiempoViaje