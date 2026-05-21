class Producto:

    def __init__(self, id_producto, nombre, descripcion, precio, stock):
        self._id_producto = id_producto
        self._nombre = nombre
        self._descripcion = descripcion
        self._precio = precio
        self._stock = stock

    #Sus respectivos getters
    def get_id_producto(self):
        return self._id_producto

    def get_nombre(self):
        return self._nombre

    def get_descripcion(self):
        return self._descripcion

    def get_precio(self):
        return self._precio

    def get_stock(self):
        return self._stock

    #Sus respectivos setters
    def set_nombre(self, nombre):
        self._nombre = nombre

    def set_descripcion(self, descripcion):
        self._descripcion = descripcion

    def set_precio(self, precio):
        self._precio = precio

    def set_stock(self, stock):
        self._stock = stock

    #Convertir la infomacion para diccionario
    def to_dict(self):
        return {
            "id_producto": self._id_producto,
            "nombre": self._nombre,
            "descripcion": self._descripcion,
            "precio": self._precio,
            "stock": self._stock
        }