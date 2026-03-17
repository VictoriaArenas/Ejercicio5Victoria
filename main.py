from clases.figura import Figura
from clases.circulo import Circulo
from clases.rectangulo import Rectangulo
from clases.triangulo import Triangulo

def main():
    cir = Circulo("Circulo,", "5")
    print()
    print("*************") 
    print(cir)
    cir.dibujar()
    cir.EstablecerColor()
    cir.ObtenerColor()
    
    rec = Rectangulo("Rectangulo,", "(1,", "2)", "(3,", "8)")
    print()
    print("*************") 
    print(rec)
    rec.dibujar()
    rec.EstablecerColor()
    rec.ObtenerColor()
    
    tri = Triangulo("Triangulo,", "20","10")
    print()
    print("*************") 
    print(tri)
    tri.dibujar()
    tri.EstablecerColor()
    tri.ObtenerColor()
    
if __name__ == '__main__': 
    main()
    
