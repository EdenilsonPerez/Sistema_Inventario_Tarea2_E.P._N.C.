class DetalleVenta:

    def __init__(self, id_detalle, id_venta, id_producto, cantidad, subtotal):
        self._id_detalle = id_detalle
        self._id_venta = id_venta
        self._id_producto = id_producto
        self._cantidad = cantidad
        self._subtotal = subtotal

    #Sus respectivos getters
    def get_id_detalle(self):
        return self._id_detalle

    def get_id_venta(self):
        return self._id_venta

    def get_id_producto(self):
        return self._id_producto

    def get_cantidad(self):
        return self._cantidad

    def get_subtotal(self):
        return self._subtotal

    #Sus respectivos setters
    def set_id_venta(self, id_venta):
        self._id_venta = id_venta

    def set_id_producto(self, id_producto):
        self._id_producto = id_producto

    def set_cantidad(self, cantidad):
        self._cantidad = cantidad

    def set_subtotal(self, subtotal):
        self._subtotal = subtotal

    #Convertir la infomacion para diccionario
    def to_dict(self):
        return {
            "id_detalle": self._id_detalle,
            "id_venta": self._id_venta,
            "id_producto": self._id_producto,
            "cantidad": self._cantidad,
            "subtotal": self._subtotal
        }