# ejercicio 2
from abc import ABC, abstractmethod

class Pago(ABC):
    @abstractmethod
    def pagar(self, monto): pass

class Efectivo(Pago):
    def pagar(self, monto): return f"Pagando {monto} en efectivo."

print(Efectivo().pagar(100))
