from models.nodo import Nodo


class ArbolProductos:
    def __init__(self):
        self.__raiz = None

    def esta_vacio(self):
        return self.__raiz is None

    def obtener_raiz(self):
        if self.__raiz is not None:
            return self.__raiz.producto.to_dict()
        return None

    # 1. INSERCION
    def insertar(self, producto):
        if self.buscar(producto.codigo) is not None:
            return False, f"Error: Ya existe un producto registrado con el codigo #{producto.codigo}."

        self.__raiz = self.__insertar_recursivo(self.__raiz, producto)
        return True, f"Producto '{producto.nombre}' (Codigo #{producto.codigo}) insertado en el arbol."

    def __insertar_recursivo(self, nodo_actual, producto):
        if nodo_actual is None:
            return Nodo(producto)

        if producto.codigo < nodo_actual.producto.codigo:
            nodo_actual.izquierdo = self.__insertar_recursivo(nodo_actual.izquierdo, producto)
        elif producto.codigo > nodo_actual.producto.codigo:
            nodo_actual.derecho = self.__insertar_recursivo(nodo_actual.derecho, producto)

        return nodo_actual

    # 2. BUSQUEDA
    def buscar(self, codigo):
        nodo = self.__buscar_recursivo(self.__raiz, int(codigo))
        if nodo is not None:
            return nodo.producto
        return None

    def __buscar_recursivo(self, nodo_actual, codigo):
        if nodo_actual is None:
            return None

        if codigo == nodo_actual.producto.codigo:
            return nodo_actual
        elif codigo < nodo_actual.producto.codigo:
            return self.__buscar_recursivo(nodo_actual.izquierdo, codigo)
        else:
            return self.__buscar_recursivo(nodo_actual.derecho, codigo)

    # 3. ELIMINACION (3 casos: hoja, 1 hijo, 2 hijos)
    def eliminar(self, codigo):
        codigo = int(codigo)
        if self.buscar(codigo) is None:
            return False, f"No se encontro ningun producto con el codigo #{codigo}."

        self.__raiz = self.__eliminar_recursivo(self.__raiz, codigo)
        return True, f"Producto con codigo #{codigo} eliminado correctamente del arbol."

    def __eliminar_recursivo(self, nodo_actual, codigo):
        if nodo_actual is None:
            return None

        if codigo < nodo_actual.producto.codigo:
            nodo_actual.izquierdo = self.__eliminar_recursivo(nodo_actual.izquierdo, codigo)
        elif codigo > nodo_actual.producto.codigo:
            nodo_actual.derecho = self.__eliminar_recursivo(nodo_actual.derecho, codigo)
        else:
            # Caso 1: Nodo hoja (sin hijos)
            if nodo_actual.izquierdo is None and nodo_actual.derecho is None:
                return None

            # Caso 2: Nodo con un solo hijo
            if nodo_actual.izquierdo is None:
                return nodo_actual.derecho
            if nodo_actual.derecho is None:
                return nodo_actual.izquierdo

            # Caso 3: Nodo con dos hijos (Sucesor In-Orden: menor del subarbol derecho)
            sucesor = self.__obtener_minimo(nodo_actual.derecho)
            nodo_actual.producto = sucesor.producto
            nodo_actual.derecho = self.__eliminar_recursivo(
                nodo_actual.derecho, sucesor.producto.codigo
            )

        return nodo_actual

    def __obtener_minimo(self, nodo):
        actual = nodo
        while actual.izquierdo is not None:
            actual = actual.izquierdo
        return actual

    # 4. RECORRIDOS DEL ARBOL
    def recorrido_inorden(self):
        resultado = []
        self.__inorden_recursivo(self.__raiz, resultado)
        return resultado

    def __inorden_recursivo(self, nodo, resultado):
        if nodo is not None:
            self.__inorden_recursivo(nodo.izquierdo, resultado)
            resultado.append(nodo.producto.to_dict())
            self.__inorden_recursivo(nodo.derecho, resultado)

    def recorrido_preorden(self):
        resultado = []
        self.__preorden_recursivo(self.__raiz, resultado)
        return resultado

    def __preorden_recursivo(self, nodo, resultado):
        if nodo is not None:
            resultado.append(nodo.producto.to_dict())
            self.__preorden_recursivo(nodo.izquierdo, resultado)
            self.__preorden_recursivo(nodo.derecho, resultado)

    def recorrido_postorden(self):
        resultado = []
        self.__postorden_recursivo(self.__raiz, resultado)
        return resultado

    def __postorden_recursivo(self, nodo, resultado):
        if nodo is not None:
            self.__postorden_recursivo(nodo.izquierdo, resultado)
            self.__postorden_recursivo(nodo.derecho, resultado)
            resultado.append(nodo.producto.to_dict())