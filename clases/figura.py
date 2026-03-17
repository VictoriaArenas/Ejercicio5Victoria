class Figura(object):
    def __init__(self, nombre):
        self.nombre = nombre
    
    def __str__(self):
        return self.nombre
    
    def dibujar(self):
        print("Dibujando figura...")
        
    def EstablecerColor(self):
        print("Estableciendo color de la figura...")
        
    def ObtenerColor(self):
        print("Obteniendo el color de la figura...")