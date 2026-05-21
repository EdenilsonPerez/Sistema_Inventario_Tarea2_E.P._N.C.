from dao.producto_dao import ProductoDAO
from model.producto import Producto

class ProductoController:

    @staticmethod
    def listar_productos():
        """
        Retorna todos los productos.
        """
        return ProductoDAO.obtener_productos()

    @staticmethod
    def agregar_producto(id_producto, nombre, descripcion, precio, stock):
        """
        Agrega un producto nuevo.
        """
        nuevo_producto = Producto(id_producto, nombre, descripcion, precio, stock)
        ProductoDAO.agregar_producto(nuevo_producto)

    @staticmethod
    def editar_producto(id_producto, nombre, descripcion, precio, stock):
        """
        Edita la información completa de un producto existente.
        """
        producto_editado = Producto(id_producto, nombre, descripcion, precio, stock)
        ProductoDAO.actualizar_producto(producto_editado)

    @staticmethod
    def eliminar_producto(id_producto):
        """
        Elimina un producto.
        """
        ProductoDAO.eliminar_producto(id_producto)

    @staticmethod
    def actualizar_stock(id_producto, nuevo_stock):
        """
        Actualiza el stock.
        """
        ProductoDAO.actualizar_stock(id_producto, nuevo_stock)

    @staticmethod
    def buscar_producto(id_producto):
        """
        Busca un producto por ID.
        """
        return ProductoDAO.buscar_producto_por_id(id_producto)

    @staticmethod
    def buscar_productos_por_texto(texto):
        """
        Busca productos cuyo ID o Nombre coincidan con el texto ingresado.
        """
        todos = ProductoDAO.obtener_productos()
        if not texto:
            return todos
        
        coincidencias = []
        texto_lower = texto.lower()
        for p in todos:
            if texto_lower in str(p.get_id_producto()) or texto_lower in p.get_nombre().lower():
                coincidencias.append(p)
        return coincidencias