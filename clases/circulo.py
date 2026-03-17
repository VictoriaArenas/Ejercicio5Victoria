from clases.figura import Figura

class Circulo(Figura):
    def __init__(self, nombre, radio):
        super().__init__(nombre)
        self.radio = radio
        
    def __str__(self):
        return super().__str__() + " radio : " + str(self.radio)