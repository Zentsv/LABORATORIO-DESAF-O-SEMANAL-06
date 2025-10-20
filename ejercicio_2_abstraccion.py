# Se aplica la abstracción creando una clase base con métodos que serán definidos por las clases hijas

from abc import ABC, abstractmethod  # Módulo para crear clases abstractas

# Clase abstracta llamada FiguraGeometrica
class FiguraGeometrica(ABC):
    # Método abstracto para calcular el área
    @abstractmethod
    def calcular_area(self):
        pass

    # Método abstracto para calcular el perímetro
    @abstractmethod
    def calcular_perimetro(self):
        pass


# Clase hija llamada Cuadrado que hereda de FiguraGeometrica
class Cuadrado(FiguraGeometrica):
    def __init__(self, lado):
        self.lado = lado

    # Implementa los métodos abstractos
    def calcular_area(self):
        return self.lado * self.lado

    def calcular_perimetro(self):
        return 4 * self.lado


# Clase hija llamada Círculo que hereda de FiguraGeometrica
class Circulo(FiguraGeometrica):
    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):
        return 3.14 * (self.radio ** 2)

    def calcular_perimetro(self):
        return 2 * 3.14 * self.radio


# Creación de objetos de las clases hijas
cuadrado1 = Cuadrado(5)
circulo1 = Circulo(3)

# Uso de los métodos implementados
print("Área del cuadrado:", cuadrado1.calcular_area())
print("Perímetro del cuadrado:", cuadrado1.calcular_perimetro())
print("Área del círculo:", circulo1.calcular_area())
print("Perímetro del círculo:", circulo1.calcular_perimetro())
