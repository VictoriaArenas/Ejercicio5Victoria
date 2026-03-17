from clases.figura import Figura

class Triangulo(Figura):
    def __init__(self, nombre, base, altura):
        super().__init__(nombre)
        self.base = base
        self.altura = altura
        
    def __str__(self):
        return super().__str__() + " base :" + str(self.base)+ ", altura:" + str(self.altura)