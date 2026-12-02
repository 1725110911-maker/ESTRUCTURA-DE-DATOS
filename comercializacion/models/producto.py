class Producto:
    def __init__(self, codigo, nombre, categoria, precio, stock):
        self.__codigo = int(codigo)
        self.__nombre = nombre
        self.__categoria = categoria
        self.__precio = float(precio)
        self.__stock = int(stock)

    @property
    def codigo(self):
        return self.__codigo

    @property
    def nombre(self):
        return self.__nombre

    @property
    def categoria(self):
        return self.__categoria

    @property
    def precio(self):
        return self.__precio

    @property
    def stock(self):
        return self.__stock

    def to_dict(self):
        return {
            'codigo': self.__codigo,
            'nombre': self.__nombre,
            'categoria': self.__categoria,
            'precio': round(self.__precio, 2),
            'stock': self.__stock
        }