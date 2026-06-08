'''
Define una clase Vehiculo con propiedades marca, modelo y año. 
Crea clases derivadas como Automovil y Motocicleta, incorporando un método para calcular 
la eficiencia de combustible y otro para proyectar la cantidad de combustible necesaria para un viaje.

'''

class Vehiculo():
    def __init__(self, marca, modelo, anio):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
    
    def CalcularEFCombustible(self):
        pass
        
    def ProyectarCombustible(self, distancia_km):
        eficiencia = self.CalcularEFCombustible()
        litros_necesarios = distancia_km / eficiencia
        return litros_necesarios

    def mostrarDatos(self):
        print(f"Vehículo: {self.marca} {self.modelo} ({self.anio})")
        print(f"  > Eficiencia: {self.CalcularEFCombustible():.1f} km/l")


class Automovil(Vehiculo):
    def __init__(self, marca, modelo, anio, km_recorridos, litros_gastados):
        super().__init__(marca, modelo, anio)
        self.km_recorridos = km_recorridos
        self.litros_gastados = litros_gastados
        
    def CalcularEFCombustible(self):
        return self.km_recorridos / self.litros_gastados
    
class Motocicleta(Vehiculo):
    def __init__(self, marca, modelo, anio, km_recorridos, litros_gastados):
        super().__init__(marca, modelo, anio)
        self.km_recorridos = km_recorridos
        self.litros_gastados = litros_gastados
    
    def CalcularEFCombustible(self):
        return self.km_recorridos / self.litros_gastados
