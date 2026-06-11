# Desarrollar una clase que represente un Cuadrado y tenga los siguientes métodos: inicializar
# el valor del lado llegando como parámetro al método __init__ (definir un atributo llamado
# lado), imprimir su perímetro y su superficie.
# 
class Cuadrado:
    def __init__(self, lado):
        self.lado = lado

    def mostrar_perimetro(self):
        perimetro = 4 * self.lado
        print("El perimetro del cuadrado es:", perimetro)

    def mostrar_superficie(self):
        superficie = self.lado ** 2
        print("La superficie del cuadrado es:", superficie)

# bloque principal
cuadrado1 = Cuadrado(3)  
cuadrado1.mostrar_perimetro()
cuadrado1.mostrar_superficie()
cuadrado2 = Cuadrado(5)  
cuadrado2.mostrar_perimetro()
cuadrado2.mostrar_superficie()