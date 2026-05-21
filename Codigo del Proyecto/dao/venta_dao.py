from model.venta import Venta
from model.detalle_venta import DetalleVenta
from utils.json_util import JsonUtil

class VentaDAO:
    RUTA_VENTAS = "data/ventas.json"
    RUTA_DETALLES = "data/detalle_ventas.json"

    #Obtener las ventas
    @classmethod
    def obtener_ventas(cls):
        datos = JsonUtil.leer_json(cls.RUTA_VENTAS)
        ventas = []

        for venta in datos:
            nueva_venta = Venta(
                venta["id_venta"],
                venta["fecha"],
                venta["total"],
                venta["id_usuario"]
            )
            ventas.append(nueva_venta)
        return ventas

    #Guardas las ventas
    @classmethod
    def guardar_ventas(cls, lista_ventas):
        datos = []

        for venta in lista_ventas:
            datos.append(venta.to_dict())
        JsonUtil.guardar_json(cls.RUTA_VENTAS, datos)

    #Agregar las ventas
    @classmethod
    def agregar_venta(cls, venta):
        ventas = cls.obtener_ventas()
        ventas.append(venta)
        cls.guardar_ventas(ventas)

    #Obtener detalles
    @classmethod
    def obtener_detalles(cls):
        datos = JsonUtil.leer_json(cls.RUTA_DETALLES)
        detalles = []

        for detalle in datos:
            nuevo_detalle = DetalleVenta(
                detalle["id_detalle"],
                detalle["id_venta"],
                detalle["id_producto"],
                detalle["cantidad"],
                detalle["subtotal"]
            )
            detalles.append(nuevo_detalle)
        return detalles

    #Guardar detalles
    @classmethod
    def guardar_detalles(cls, lista_detalles):
        datos = []

        for detalle in lista_detalles:
            datos.append(detalle.to_dict())
        JsonUtil.guardar_json(cls.RUTA_DETALLES, datos)

    #Agregar detalle
    @classmethod
    def agregar_detalle(cls, detalle):
        detalles = cls.obtener_detalles()
        detalles.append(detalle)
        cls.guardar_detalles(detalles)