# Clase base llamada Vehiculo
# Representa la clase general de la cual heredarán otras clases
class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    # Método que describe una acción común para todos los vehículos
    def encender(self):
        print(f"El vehículo {self.marca} {self.modelo} está encendido.")


# Clase hija llamada Auto que hereda de Vehiculo
# Hereda atributos y métodos de la clase base
class Auto(Vehiculo):
    def __init__(self, marca, modelo, tipo):
        # Se usa super() para llamar al constructor de la clase base
        super().__init__(marca, modelo)
        self.tipo = tipo  # Atributo adicional propio de la clase Auto

    # Método propio de la clase hija
    def mostrar_info(self):
        print(f"Auto {self.marca} {self.modelo}, tipo: {self.tipo}")


# Clase hija llamada Moto que también hereda de Vehiculo
class Moto(Vehiculo):
    def __init__(self, marca, modelo, cilindrada):
        super().__init__(marca, modelo)
        self.cilindrada = cilindrada

    def mostrar_info(self):
        print(f"Moto {self.marca} {self.modelo}, cilindrada: {self.cilindrada}cc")


# Creación de objetos de ambas clases hijas
auto1 = Auto("Toyota", "Yaris", "Gasolina")
moto1 = Moto("Honda", "CBR", 250)

# Se aplican los métodos heredados y propios
auto1.encender()        # Método heredado
auto1.mostrar_info()    # Método propio
moto1.encender()        # Método heredado
moto1.mostrar_info()    # Método propio
