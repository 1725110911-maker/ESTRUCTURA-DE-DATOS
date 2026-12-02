import web
from models.producto import Producto
from models.arbol_productos import ArbolProductos

render = web.template.render('views/', base='layout')
catalogo_abb = ArbolProductos()


class Index:
    def GET(self, mensaje=None, tipo_mensaje="info", producto_buscado=None, recorrido_activo=None):
        if recorrido_activo is None:
            parametros = web.input(recorrido="inorden")
            recorrido_activo = parametros.recorrido

        if recorrido_activo == "preorden":
            lista_productos = catalogo_abb.recorrido_preorden()
            titulo_recorrido = "Recorrido Pre-Orden (Raiz - Izquierda - Derecha)"
        elif recorrido_activo == "postorden":
            lista_productos = catalogo_abb.recorrido_postorden()
            titulo_recorrido = "Recorrido Post-Orden (Izquierda - Derecha - Raiz)"
        else:
            recorrido_activo = "inorden"
            lista_productos = catalogo_abb.recorrido_inorden()
            titulo_recorrido = "Recorrido In-Orden (Ordenado por Codigo)"

        datos = {
            'productos': lista_productos,
            'total': len(lista_productos),
            'raiz': catalogo_abb.obtener_raiz(),
            'producto_buscado': producto_buscado,
            'recorrido': recorrido_activo,
            'titulo_recorrido': titulo_recorrido
        }

        return render.index(datos, mensaje, tipo_mensaje)

    def POST(self):
        formulario = web.input(
            accion="",
            codigo="",
            nombre="",
            categoria="",
            precio="0",
            stock="0",
            recorrido="inorden"
        )

        accion = formulario.accion
        recorrido = formulario.recorrido

        if accion == "insertar":
            nombre = formulario.nombre.strip()
            categoria = formulario.categoria.strip()

            try:
                codigo = int(formulario.codigo)
                precio = float(formulario.precio)
                stock = int(formulario.stock)
            except ValueError:
                return self.GET("Error: Codigo, precio y stock deben ser valores numericos.", "error", None, recorrido)

            if codigo <= 0 or not nombre or not categoria or precio <= 0 or stock < 0:
                return self.GET("Completa todos los campos con valores validos.", "error", None, recorrido)

            nuevo_producto = Producto(codigo, nombre, categoria, precio, stock)
            exito, msg = catalogo_abb.insertar(nuevo_producto)
            return self.GET(msg, "success" if exito else "warning", None, recorrido)

        elif accion == "buscar":
            try:
                codigo = int(formulario.codigo)
            except ValueError:
                return self.GET("Ingresa un codigo numerico valido para buscar.", "error", None, recorrido)

            encontrado = catalogo_abb.buscar(codigo)
            if encontrado is not None:
                return self.GET(
                    f"Producto localizado en el arbol: #{encontrado.codigo} - {encontrado.nombre}.",
                    "success",
                    encontrado.to_dict(),
                    recorrido
                )
            return self.GET(f"El codigo #{codigo} no existe en el catalogo.", "warning", None, recorrido)

        elif accion == "eliminar":
            try:
                codigo = int(formulario.codigo)
            except ValueError:
                return self.GET("Ingresa un codigo numerico valido para eliminar.", "error", None, recorrido)

            exito, msg = catalogo_abb.eliminar(codigo)
            return self.GET(msg, "success" if exito else "warning", None, recorrido)

        return self.GET(recorrido_activo=recorrido)