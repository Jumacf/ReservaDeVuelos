from modelo2 import SistemaDeReservas
from vista import VistaConsolaReservas

class ControladorReservas:
    def __init__(self):
        self.modelo = SistemaDeReservas()
        self.vista = VistaConsolaReservas()

    def ejecutar(self):
        while True:
            opcion = self.vista.mostrar_menu()
            if opcion == "1":
                vuelos = self.modelo.obtener_vuelos()
                self.vista.mostrar_vuelos(vuelos)
            elif opcion == "2":
                numero, nombre = self.vista.solicitar_datos_reserva()
                exito = self.modelo.reservar_vuelo(numero, nombre)
                if exito:
                    self.vista.mostrar_mensaje("¡Reserva realizada con éxito!")
                else:
                    self.vista.mostrar_mensaje("No se pudo realizar la reserva. Verifique el número de vuelo o asientos disponibles.")
            elif opcion == "3":
                reservas = self.modelo.obtener_reservas()
                self.vista.mostrar_reservas(reservas)
            elif opcion == "4":
                self.vista.mostrar_mensaje("¡Hasta luego!")
                break
            else:
                self.vista.mostrar_mensaje("Opción no válida.")