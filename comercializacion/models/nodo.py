class Nodo:
    def __init__(self, producto):
        self.__producto = producto
        self.__izquierdo = None
        self.__derecho = None

    @property
    def producto(self):
        return self.__producto

    @producto.setter
    def producto(self, nuevo_producto):
        self.__producto = nuevo_producto

    @property
    def izquierdo(self):
        return self.__izquierdo

    @izquierdo.setter
    def izquierdo(self, nodo):
        self.__izquierdo = nodo

    @property
    def derecho(self):
        return self.__derecho

    @derecho.setter
    def derecho(self, nodo):
        self.__derecho = nodo