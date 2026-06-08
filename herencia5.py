'''

Crea una clase Producto con propiedades nombre, precio y fecha de vencimiento. 
Deriva clases como ProductoAlimenticio y ProductoElectrónico, y añade métodos para 
aplicar descuentos basados en la fecha actual y en ciertas condiciones.


'''
from datetime import datetime, timedelta
class Producto():
    def __init__(self, nombre, precio, vencimiento):
        self.nombre = nombre
        self.precio = precio
        self.vencimiento = datetime.strptime(vencimiento, "%Y-%m-%d")
    
    def AplicarDescuento():
        pass

class ProductoAlimenticio(Producto):
    def __init__(self, nombre, precio, vencimiento):
        super().__init__(nombre, precio, vencimiento)
        
    def AplicarDescuento(self):
        
        # lo hice con gemini si? ok.
        hoy = datetime.now()
        dias_restantes = (self.vencimiento - hoy).days
        
        # REGLA: Si vence en menos de 3 días, 50% de descuento (remate)
        if 0 <= dias_restantes <= 3:
            print(f"  > [DEBUG] ¡Alerta! Vence en {dias_restantes} días. Aplicando 50% de descuento.")
            return self.precio * 0.50
        elif dias_restantes < 0:
            print("  > [DEBUG] ¡ESTÁ VENCIDO! No se puede vender.")
            return 0.0
        else:
            print(f"  > [DEBUG] Faltan {dias_restantes} días para el vencimiento. Precio normal.")
            return self.precio
            
            
class ProductoElectronico(Producto):
    def __init__(self, nombre, precio, vencimiento, tiene_garantia_extendida):
        super().__init__(nombre, precio, vencimiento)
        self.tiene_garantia_extendida = tiene_garantia_extendida
        
    def AplicarDescuento(self):
        if self.tiene_garantia_extendida:
            print("  > [DEBUG] Cliente lleva garantía extendida. Aplicando 10% de descuento en el producto.")
            return self.precio * 0.90
        return self.precio
        
