class Vehiculo:
    def arrancar(self):
        print("El vehículo está arrancando")

class Moto(Vehiculo):
    def arrancar(self):
        print("La moto arranca con el botón de encendido")

vehiculo = Vehiculo()
moto = Moto()

vehiculo.arrancar()
moto.arrancar()