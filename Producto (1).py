class Producto:

    def __init__(self,nombre,precio,cantidad):
        self.nombre=nombre
        self.precio=precio
        self.cantidad=cantidad

    def to_json(self):
        return self.__dict__