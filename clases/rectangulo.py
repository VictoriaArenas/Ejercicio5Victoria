from clases.figura import Figura

class Rectangulo(Figura):
    def __init__(self, nombre, punto1x, punto1y, punto2x, punto2y):
        super().__init__(nombre)
        self.punto1x = punto1x
        self.punto1y = punto1y
        self.punto2x = punto2x
        self.punto2y = punto2y
        
    def __str__(self):
        return super().__str__() + " punto x: " + str(self.punto1x)+ " " + str(self.punto1y)+ ", punto y: " + str(self.punto2x)+ " " + str(self.punto2y)
    
