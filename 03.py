# Ejecicio 1
from abc import ABC, abstractmethod

class Figura(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimetro(self):
        pass

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

rect = Rectangulo(5, 3)
print("Área del rectángulo:", rect.area())
print("Perímetro del rectángulo:", rect.perimetro())

