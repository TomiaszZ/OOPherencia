'''

Diseña una jerarquía de clases de animales, con clases base como Animal y derivadas como Perro y Gato. 
Cada clase debe tener un método para emitir su sonido característico. 
Agrega un método en la clase base para mostrar detalles generales.


'''

class Animales():
    def __init__(self, nombre, peso):
        self.nombre = nombre
        self.peso = peso
    
    def HacerSonido(self):
        pass
    
    def mostrarDatos(self):
        print(f"{self.nombre}:")
        print(f"> {self.peso}:")
        self.HacerSonido()


class Perro(Animales):
    def __init__(self, nombre, peso):
        super().__init__(nombre, peso)
        
    def HacerSonido(self):
        print("guau gau guau")
    
class Gato(Animales):
    def __init__(self, nombre, peso):
        super().__init__(nombre, peso)
    
    def HacerSonido(self):
        print("mewo mewo meow meow")
        
        
        
