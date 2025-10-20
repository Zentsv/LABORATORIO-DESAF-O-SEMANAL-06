# Clase Vehiculo aplica el paradigma de Programación Orientada a Objetos (POO)
# Se muestran tres métodos especiales: __init__, __str__ y __len__

class Vehiculo:
    # Método especial __init__ se usa para inicializar los atributos del objeto
    def __init__(self, marca, modelo, tipo):
        self.marca = marca
        self.modelo = modelo
        self.tipo = tipo  # Puede ser gasolina, eléctrico o híbrido
        self.caracteristicas = ["Avanzar", "Frenar", "Encender"]

    # Método especial __str__ devuelve una descripción legible del objeto
    def __str__(self):
        return f"Vehículo {self.marca} modelo {self.modelo}, tipo {self.tipo}"

    # Método especial __len__ devuelve la cantidad de características del vehículo
    def __len__(self):
        return len(self.caracteristicas)


# Creación de un objeto de la clase Vehiculo
auto1 = Vehiculo("Toyota", "Corolla", "Gasolina")

# Se imprimen los valores aplicando los métodos especiales
print(auto1)                # Llama automáticamente al método __str__
print("Número de funciones:", len(auto1))  # Llama automáticamente al método __len__
