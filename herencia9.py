'''
Diseña una jerarquía de clases con Tienda como clase base y TiendaRopa y TiendaElectrónica como clases derivadas. 
Agrega métodos para gestionar el inventario (agregar, eliminar) y calcular el total de ventas, y 
un método en la clase base para mostrar información general.

'''

class Tienda():
    def __init__(self, nombre, local):
        self.nombre = nombre
        self.local = local
        self.inventario = {}
        self.ventas_totales = 0
    
    def agregarObjeto(self, producto, precio):
        self.inventario[producto] = precio
        print(f"> Agregado al inventario: {producto} (${precio:.2f})")
    
    def eliminarObjeto(self, producto):
        if producto in self.inventario:
            del self.inventario[producto]
        else:
            print("eso no existe sea serio siervo")
            
    def MostrarInfo(self):
        print(f"\n--- TIENDA: {self.nombre} (Local: {self.local}) ---")
        print(f"  > Inventario Actual: {list(self.inventario.keys())}")
        print(f"  > Caja Total de Ventas: ${self.ventas_totales:.2f}")

class TiendaRopa(Tienda):
    def __init__(self, nombre, local):
        super().__init__(nombre,local)

class TiendaElectrónica(Tienda):
    def __init__(self, nombre, local):
        super().__init__(nombre,local)