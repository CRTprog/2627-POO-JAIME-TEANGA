class Auto:
    """Representa un automóvil del mundo real."""

    def __init__(self, marca, modelo, color, velocidad=0):
        
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.velocidad = velocidad

    # Método 1
    def acelerar(self, incremento):
        self.velocidad += incremento
        print(f"El {self.marca} {self.modelo} aceleró. Velocidad actual: {self.velocidad} km/h")

    # Método 2
    def frenar(self):
        self.velocidad = 0
        print(f"El {self.marca} {self.modelo} se detuvo. Velocidad actual: {self.velocidad} km/h")

    def mostrar_info(self):
        print(f"Auto: {self.marca} {self.modelo}, color {self.color}")


# Creación de dos objetos diferentes
auto1 = Auto("Toyota", "Corolla", "Rojo")
auto2 = Auto("Chevrolet", "Spark", "Azul")

# Uso de los objetos
auto1.mostrar_info()
auto1.acelerar(60)
auto1.frenar()

print()

auto2.mostrar_info()
auto2.acelerar(40)
auto2.acelerar(20)
auto2.frenar()
