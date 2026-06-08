'''
Define una clase Pago con propiedades de  monto y fecha. 
Crea clases derivadas como PagoTarjeta y PagoPayPal, implementando métodos para procesar pagos, 
generar recibos y mostrar detalles de pago en la clase base.

profe me da alta paja porfavor

'''
from datetime import datetime

class Pago():
    def __init__(self, monto, fecha):
        self.monto = monto
        self.fecha = fecha
        self.procesado = False
        self.metodo_pago = "Genérico"
    
    def ProcesarPago(self):
        pass
        
    def GenerarRecibo(self):
        print(f"Fecha: {self.fecha}")
        print(f"Método de Pago: {self.metodo_pago}")
        print(f"Monto: ${self.monto:.2f}")
        print(f"Estado: {'APROBADO' if self.procesado else 'PENDIENTE/RECHAZADO'}")


class PagoTarjeta(Pago):
    def __init__(self, monto, fecha, nro_tarjeta, banco):
        super().__init__(monto, fecha)
        self.metodo_pago = "Tarjeta de credito/Débito"
        self.nro_tarjeta = nro_tarjeta
        self.banco = banco
        
    def ProcesarPago(self):
        print(f"  > [DEBUG] Conectando con la pasarela bancaria de {self.banco}...")
        if len(self.nro_tarjeta) == 16:
            self.procesado = True
            tarjeta_oculta = f"**** **** **** {self.nro_tarjeta[-4:]}"
            print(f"  > [DEBUG] Pago autorizado con la tarjeta {tarjeta_oculta}.")
        else:
            print("  > [DEBUG] ERROR: Número de tarjeta inválido.")
            self.procesado = False


class PagoPayPal(Pago):
    def __init__(self, monto, fecha, correo_usuario):
        super().__init__(monto, fecha)
        self.metodo_pago = "PayPal"
        self.correo_usuario = correo_usuario
        
    def ProcesarPago(self):
        print(f"  > [DEBUG] Redirigiendo a la API de PayPal para el usuario: {self.correo_usuario}...")
        if "@" in self.correo_usuario:
            self.procesado = True
            print("  > [DEBUG] Token de PayPal validado. Pago procesado con éxito.")
        else:
            print("  > [DEBUG] ERROR: Cuenta de PayPal no válida.")
            self.procesado = False