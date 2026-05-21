from model.producto import Producto
from utils.json_util import JsonUtil

class ProductoDAO:
    RUTA_ARCHIVO = "data/productos.json"

    @classmethod
    def obtener_productos(cls):
        """
        Obtiene todos los productos.
        """
        datos = JsonUtil.leer_json(cls.RUTA_ARCHIVO)
        productos = []
        for producto in datos:
            nuevo_producto = Producto(
                producto["id_producto"],
                producto["nombre"],
                producto["descripcion"],
                producto["precio"],
                producto["stock"]
            )
            productos.append(nuevo_producto)
        return productos

    @classmethod
    def guardar_productos(cls, lista_productos):
        """
        Guarda todos los productos.
        """
        datos = []
        for producto in lista_productos:
            datos.append(producto.to_dict())
        JsonUtil.guardar_json(cls.RUTA_ARCHIVO, datos)

    @classmethod
    def agregar_producto(cls, producto):
        """
        Agrega un producto nuevo.
        """
        productos = cls.obtener_productos()
        productos.append(producto)
        cls.guardar_productos(productos)

    @classmethod
    def buscar_producto_por_id(cls, id_producto):
        """
        Busca un producto por ID.
        """
        productos = cls.obtener_productos()
        for producto in productos:
            if producto.get_id_producto() == id_producto:
                return producto
        return None

    @classmethod
    def eliminar_producto(cls, id_producto):
        """
        Elimina un producto por ID.
        """
        productos = cls.obtener_productos()
        nueva_lista = []
        for producto in productos:
            if producto.get_id_producto() != id_producto:
                nueva_lista.append(producto)
        cls.guardar_productos(nueva_lista)

    @classmethod
    def actualizar_stock(cls, id_producto, nuevo_stock):
        """
        Actualiza el stock de un producto.
        """
        productos = cls.obtener_productos()
        for producto in productos:
            if producto.get_id_producto() == id_producto:
                producto.set_stock(nuevo_stock)
        cls.guardar_productos(productos)

    @classmethod
    def actualizar_producto(cls, producto_editado):
        """
        Busca un producto por su ID y actualiza todos sus atributos en el JSON.
        """
        productos = cls.obtener_productos()
        for i, producto in enumerate(productos):
            if producto.get_id_producto() == producto_editado.get_id_producto():
                productos[i] = producto_editado
                break
        cls.guardar_productos(productos)