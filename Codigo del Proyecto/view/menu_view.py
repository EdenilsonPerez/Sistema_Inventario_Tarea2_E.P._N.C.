import tkinter as tk
from view.producto_view import ProductoView
from view.venta_view import VentaView
from view.reporte_view import ReporteView

class MenuView:
    def __init__(self, usuario):
        self.usuario = usuario

        # Datos para la ventana
        self.ventana = tk.Tk()
        self.ventana.title("Menú Principal")
        self.ventana.geometry("500x480")
        self.ventana.resizable(False, False)
        self.centrar_ventana()

        #Titulo
        self.label_titulo = tk.Label(
            self.ventana,
            text="SISTEMA INVENTARIO DE BEBIDAS",
            font=("Arial", 16, "bold")
        )
        self.label_titulo.pack(pady=20)

        #Usuario
        self.label_usuario = tk.Label(
            self.ventana,
            text=f"Bienvenido: {self.usuario.get_usuario()} ({self.usuario.get_tipo_usuario()})",
            font=("Arial", 12, "italic")
        )
        self.label_usuario.pack(pady=10)

        #Botones de la interfaz
        self.boton_productos = tk.Button(
            self.ventana,
            text="Gestión Productos",
            width=25,
            height=2,
            bg="#d1ecf1",
            command=self.abrir_productos
        )
        self.boton_productos.pack(pady=10)

        self.boton_ventas = tk.Button(
            self.ventana,
            text="Registrar Venta",
            width=25,
            height=2,
            bg="#d1ecf1",
            command=self.abrir_ventas
        )
        self.boton_ventas.pack(pady=10)

        #Reportes e historial , solo para el aministrador
        if self.usuario.get_tipo_usuario() == "Administrador":
            self.boton_reportes = tk.Button(
                self.ventana,
                text="Historial y Reporte Ventas",
                width=25,
                height=2,
                bg="#d1ecf1",
                command=self.abrir_reportes
            )
            self.boton_reportes.pack(pady=10)

        self.boton_salir = tk.Button(
            self.ventana,
            text="Cerrar Sesión",
            width=25,
            height=2,
            bg="#d1ecf1",
            command=self.cerrar_sesion
        )
        self.boton_salir.pack(pady=10)

        self.ventana.mainloop()

    def centrar_ventana(self):
        self.ventana.update_idletasks()
        ancho = 500
        alto = 480
        pantalla_ancho = self.ventana.winfo_screenwidth()
        pantalla_alto = self.ventana.winfo_screenheight()
        x = (pantalla_ancho // 2) - (ancho // 2)
        y = (pantalla_alto // 2) - (alto // 2)
        self.ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

    def abrir_productos(self):
        #Se pasa el usuario para validar permisos en ventana de gestion
        ProductoView(self.usuario)

    def abrir_ventas(self):
        VentaView(self.usuario) # Hacia interfaz de ventas

    def abrir_reportes(self):
        ReporteView() #Hacia interfaz de reporte

    def cerrar_sesion(self): #Cierre y del sistema
        self.ventana.destroy()
        from view.login_view import LoginView
        LoginView()