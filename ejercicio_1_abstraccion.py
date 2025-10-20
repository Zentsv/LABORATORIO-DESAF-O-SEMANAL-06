# La abstracción se aplica al definir clases generales que representan conceptos del mundo real
# sin mostrar los detalles internos de su funcionamiento.

from abc import ABC, abstractmethod  # Se importa para crear clases abstractas

# Clase abstracta llamada Dispositivo
class Dispositivo(ABC):
    def __init__(self, marca):
        self.marca = marca

    # Método abstracto que debe ser implementado por las clases hijas
    @abstractmethod
    def encender(self):
        pass


# Clase hija llamada Laptop que hereda de Dispositivo
class Laptop(Dispositivo):
    def encender(self):
        print(f"La laptop de marca {self.marca} está encendiendo...")


# Clase hija llamada Celular que hereda de Dispositivo
class Celular(Dispositivo):
    def encender(self):
        print(f"El celular de marca {self.marca} está encendiendo...")


# Creación de objetos de las clases hijas
laptop1 = Laptop("Lenovo")
celular1 = Celular("Samsung")

# Llamado de los métodos implementados
laptop1.encender()
celular1.encender()
