class VistaConsolaReservas:
    def mostrar_menu(self):
        print("\n1. Ver vuelos\n2. Reservar vuelo\n3. Ver reservas\n4. Salir")
        return input("Seleccione una opción: ")

    def mostrar_vuelos(self, vuelos):
        print("\nVuelos disponibles:")
        for vuelo in vuelos:
            print(f"Número: {vuelo.numero}, Destino: {vuelo.destino}, Asientos: {vuelo.asientos}")

    def solicitar_datos_reserva(self):
        numero = input("Ingrese el número de vuelo: ")
        nombre = input("Ingrese su nombre: ")
        return numero, nombre

    def mostrar_reservas(self, reservas):
        print("\nReservas realizadas:")
        for reserva in reservas:
            print(f"Pasajero: {reserva.nombre_pasajero}, Vuelo: {reserva.vuelo.numero} ({reserva.vuelo.destino})")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)