from datetime import datetime
from dao.venta_dao import VentaDAO
from dao.producto_dao import ProductoDAO
from dao.usuario_dao import UsuarioDAO
from model.venta import Venta
from model.detalle_venta import DetalleVenta


class VentaController:

    @staticmethod
    def registrar_venta(id_usuario, carrito, descuento_monto=0.0):
        """
        Registra una venta completa restando el descuento autorizado al total general.
        """
        ventas = VentaDAO.obtener_ventas()
        nuevo_id_venta = len(ventas) + 1
        total_venta = 0
        detalles_creados = []
        detalles_actuales = VentaDAO.obtener_detalles()
        id_detalle = len(detalles_actuales) + 1

        for item in carrito:
            producto = ProductoDAO.buscar_producto_por_id(item["id_producto"])
            if producto is None:
                raise Exception(f"Producto con ID {item['id_producto']} no encontrado.")

            cantidad = item["cantidad"]

            if cantidad > producto.get_stock():
                raise Exception(f"Stock insuficiente para '{producto.get_nombre()}'. Disponible: {producto.get_stock()}")

            subtotal = cantidad * producto.get_precio()
            total_venta += subtotal

            detalle = DetalleVenta(
                id_detalle,
                nuevo_id_venta,
                producto.get_id_producto(),
                cantidad,
                subtotal
            )
            detalles_creados.append(detalle)
            id_detalle += 1

            # Actualizar stock
            nuevo_stock = producto.get_stock() - cantidad
            ProductoDAO.actualizar_stock(producto.get_id_producto(), nuevo_stock)

        # Aplicar el descuento total si existe
        total_final = max(0.0, total_venta - descuento_monto)

        nueva_venta = Venta(
            nuevo_id_venta,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            total_final,
            id_usuario
        )

        VentaDAO.agregar_venta(nueva_venta)

        for detalle in detalles_creados:
            VentaDAO.agregar_detalle(detalle)

        return nueva_venta

    @staticmethod
    def obtener_historial_completo():
        """
        Retorna la lista de todas las ventas ordenadas por fecha reciente.
        """
        return sorted(VentaDAO.obtener_ventas(), key=lambda v: v.get_fecha(), reverse=True)

    @staticmethod
    def obtener_detalles_de_venta(id_venta):
        """
        Retorna todos los detalles asociados a una venta específica y el nombre del producto.
        """
        todos_detalles = VentaDAO.obtener_detalles()
        detalles_filtrados = []
        for d in todos_detalles:
            if d.get_id_venta() == id_venta:
                p = ProductoDAO.buscar_producto_por_id(d.get_id_producto())
                nombre_p = p.get_nombre() if p else "Desconocido"
                detalles_filtrados.append({
                    "id_detalle": d.get_id_detalle(),
                    "producto": nombre_p,
                    "cantidad": d.get_cantidad(),
                    "subtotal": d.get_subtotal()
                })
        return detalles_filtrados

    @staticmethod
    def obtener_reporte_ventas_por_usuario():
        """
        Suma los totales de venta por usuario y cruza con sus nombres reales.
        """
        ventas = VentaDAO.obtener_ventas()
        usuarios = UsuarioDAO.obtener_usuarios()
        
        #Mapear nombres por id
        mapa_usuarios = {u.get_id_usuario(): u.get_usuario() for u in usuarios}
        reporte_acumulado = {u.get_usuario(): 0.0 for u in usuarios}

        for v in ventas:
            nombre_u = mapa_usuarios.get(v.get_id_usuario(), f"ID: {v.get_id_usuario()}")
            if nombre_u not in reporte_acumulado:
                reporte_acumulado[nombre_u] = 0.0
            reporte_acumulado[nombre_u] += v.get_total()

        #Ordenar de mayor a menor según lo vendido
        return sorted(reporte_acumulado.items(), key=lambda x: x[1], reverse=True)