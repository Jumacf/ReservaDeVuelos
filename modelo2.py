class Vuelo:
    def __init__(self, numero, destino, asientos):
        self.numero = numero
        self.destino = destino
        self.asientos = asientos

class Reserva:
    def __init__(self, nombre_pasajero, vuelo):
        self.nombre_pasajero = nombre_pasajero
        self.vuelo = vuelo

class SistemaDeReservas:
    def __init__(self):
        self.vuelos = [
            Vuelo("AR001", "Buenos Aires", 5),
            Vuelo("AR002", "Córdoba", 3),
            Vuelo("AR003", "Mendoza", 2),
            Vuelo("AR004", "Bariloche", 4),
            Vuelo("AR005", "Salta", 3)
        ]
        self.reservas = []

    def obtener_vuelos(self):
        return self.vuelos

    def reservar_vuelo(self, numero_vuelo, nombre_pasajero):
        numero_vuelo = numero_vuelo.strip().upper()
        for vuelo in self.vuelos:
            if vuelo.numero.upper() == numero_vuelo and vuelo.asientos > 0:
                vuelo.asientos -= 1
                reserva = Reserva(nombre_pasajero, vuelo)
                self.reservas.append(reserva)
                return True
        return False

    def obtener_reservas(self):
        return self.reservas