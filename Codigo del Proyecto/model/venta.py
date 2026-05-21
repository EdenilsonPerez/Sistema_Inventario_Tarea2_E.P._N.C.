class Venta:

    def __init__(self, id_venta, fecha, total, id_usuario):
        self._id_venta = id_venta
        self._fecha = fecha
        self._total = total
        self._id_usuario = id_usuario

    #Sus respectivos getters
    def get_id_venta(self):
        return self._id_venta

    def get_fecha(self):
        return self._fecha

    def get_total(self):
        return self._total

    def get_id_usuario(self):
        return self._id_usuario

    #Sus respectivos setters
    def set_fecha(self, fecha):
        self._fecha = fecha

    def set_total(self, total):
        self._total = total

    def set_id_usuario(self, id_usuario):
        self._id_usuario = id_usuario

    #Convertir la infomacion para diccionario
    def to_dict(self):
        return {
            "id_venta": self._id_venta,
            "fecha": self._fecha,
            "total": self._total,
            "id_usuario": self._id_usuario
        }