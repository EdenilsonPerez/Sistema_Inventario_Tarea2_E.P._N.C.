import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from controller.producto_controller import ProductoController
from controller.venta_controller import VentaController

class VentaView:
    def __init__(self, usuario):
        self.usuario = usuario

        #Datos para la ventana
        self.ventana = tk.Toplevel()
        self.ventana.title("Registrar Venta")
        self.ventana.geometry("750x580")
        self.ventana.resizable(False, False)
        self.centrar_ventana()

        #Titulo
        self.label_titulo = tk.Label(
            self.ventana,
            text="REGISTRO DE VENTAS",
            font=("Arial", 16, "bold")
        )
        self.label_titulo.pack(pady=10)

        #Panel: buscador en tiempo real
        self.frame_busqueda = tk.LabelFrame(self.ventana, text=" Buscar Producto (Filtro por ID o Nombre) ")
        self.frame_busqueda.pack(fill="x", padx=15, pady=5)

        tk.Label(self.frame_busqueda, text="Texto a buscar:").pack(side="left", padx=5, pady=5)
        self.entry_buscar = tk.Entry(self.frame_busqueda, width=40)
        self.entry_buscar.pack(side="left", padx=5, pady=5)
        self.entry_buscar.bind("<KeyRelease>", self.filtrar_productos) #Evento dinamico en tiempo real

        # Tabla de productos
        columnas = ("ID", "Nombre", "Precio", "Stock Disponible")
        self.tabla = ttk.Treeview(self.ventana, columns=columnas, show="headings", height=10)

        for columna in columnas:
            self.tabla.heading(columna, text=columna)
            self.tabla.column(columna, width=170, anchor="center")
        self.tabla.pack(pady=10)

        #Frame para cantidad y descuento
        self.frame_operaciones = tk.Frame(self.ventana)
        self.frame_operaciones.pack(pady=10)

        #Entrada Cantidad
        tk.Label(self.frame_operaciones, text="Cantidad a vender:", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=5, pady=5)
        self.entry_cantidad = tk.Entry(self.frame_operaciones, width=12)
        self.entry_cantidad.grid(row=0, column=1, padx=5, pady=5)

        #Entrada Descuento
        tk.Label(self.frame_operaciones, text="Descuento Fijo ($):", font=("Arial", 10)).grid(row=1, column=0, padx=5, pady=5)
        self.entry_descuento = tk.Entry(self.frame_operaciones, width=12)
        self.entry_descuento.insert(0, "0.0")
        self.entry_descuento.grid(row=1, column=1, padx=5, pady=5)

        #Deshabilitar el descuento si no es administrador
        if self.usuario.get_tipo_usuario() != "Administrador":
            self.entry_descuento.config(state=tk.DISABLED)
            tk.Label(self.frame_operaciones, text="* Solo administradores pueden aplicar descuentos", fg="red", font=("Arial", 8)).grid(row=2, column=0, columnspan=2)

        #boton de vender
        self.boton_vender = tk.Button(
            self.ventana,
            text="Procesar y Registrar Venta",
            width=30,
            height=2,
            bg="#d4edda",
            font=("Arial", 11, "bold"),
            command=self.registrar_venta
        )
        self.boton_vender.pack(pady=15)
        self.cargar_productos()

    def centrar_ventana(self):
        self.ventana.update_idletasks()
        ancho = 750
        alto = 580
        pantalla_ancho = self.ventana.winfo_screenwidth()
        pantalla_alto = self.ventana.winfo_screenheight()
        x = (pantalla_ancho // 2) - (ancho // 2)
        y = (pantalla_alto // 2) - (alto // 2)
        self.ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

    def cargar_productos(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        
        productos = ProductoController.listar_productos()
        for producto in productos:
            self.tabla.insert(
                "",
                tk.END,
                values=(
                    producto.get_id_producto(),
                    producto.get_nombre(),
                    producto.get_precio(),
                    producto.get_stock()
                )
            )

    def filtrar_productos(self, event):
        """
        Filtra la lista de productos de forma interactiva mientras el usuario escribe.
        """
        texto = self.entry_buscar.get()
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        
        productos_filtrados = ProductoController.buscar_productos_por_texto(texto)
        for producto in productos_filtrados:
            self.tabla.insert(
                "",
                tk.END,
                values=(
                    producto.get_id_producto(),
                    producto.get_nombre(),
                    producto.get_precio(),
                    producto.get_stock()
                )
            )

    def registrar_venta(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un producto de la tabla")
            return

        try:
            cantidad = int(self.entry_cantidad.get())
            if cantidad <= 0:
                raise ValueError()
        except:
            messagebox.showerror("Error", "Ingrese una cantidad entera válida y mayor a cero.")
            return

        #Procesar descuento solo si esta habilitado (es es admin)
        descuento_monto = 0.0
        if self.usuario.get_tipo_usuario() == "Administrador":
            try:
                descuento_monto = float(self.entry_descuento.get())
                if descuento_monto < 0:
                    raise ValueError()
            except:
                messagebox.showerror("Error", "El descuento debe ser un monto numérico positivo.")
                return

        item = self.tabla.item(seleccion)
        id_producto = item["values"][0]

        carrito = [
            {
                "id_producto": id_producto,
                "cantidad": cantidad
            }
        ]

        try:
            #Registrar venta usando el controlador
            venta = VentaController.registrar_venta(
                self.usuario.get_id_usuario(),
                carrito,
                descuento_monto
            )

            messagebox.showinfo(
                "Venta Exitosa",
                f"Venta registrada correctamente.\nTotal Neto Cobrado: ${venta.get_total():.2f}"
            )

            #Limpiar entradas e inicializar
            self.entry_cantidad.delete(0, tk.END)
            self.entry_buscar.delete(0, tk.END)
            if self.usuario.get_tipo_usuario() == "Administrador":
                self.entry_descuento.delete(0, tk.END)
                self.entry_descuento.insert(0, "0.0")
            self.cargar_productos()

        except Exception as e:
            #Captura excepciones controladas (como falta de stock) lanzadas desde el controlador
            messagebox.showerror("Error en Transacción", str(e))