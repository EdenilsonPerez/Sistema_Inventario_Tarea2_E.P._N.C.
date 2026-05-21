import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from controller.producto_controller import ProductoController

class ProductoView:
    def __init__(self, usuario):
        self.usuario = usuario

        #Datos para la ventana
        self.ventana = tk.Toplevel()
        self.ventana.title("Gestión de Productos")
        self.ventana.geometry("750x550")
        self.ventana.resizable(False, False)
        self.centrar_ventana()

        #Titulo
        self.label_titulo = tk.Label(
            self.ventana,
            text="GESTIÓN DE PRODUCTOS",
            font=("Arial", 16, "bold")
        )
        self.label_titulo.pack(pady=10)

        # Datos para el frame del formulario
        self.frame_formulario = tk.Frame(self.ventana)
        self.frame_formulario.pack(pady=10)

        #ID
        tk.Label(self.frame_formulario, text="ID:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.entry_id = tk.Entry(self.frame_formulario)
        self.entry_id.grid(row=0, column=1, padx=5, pady=5)

        #nombre
        tk.Label(self.frame_formulario, text="Nombre:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.entry_nombre = tk.Entry(self.frame_formulario)
        self.entry_nombre.grid(row=1, column=1, padx=5, pady=5)

        #descripcion
        tk.Label(self.frame_formulario, text="Descripción:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.entry_descripcion = tk.Entry(self.frame_formulario)
        self.entry_descripcion.grid(row=2, column=1, padx=5, pady=5)

        #Precio
        tk.Label(self.frame_formulario, text="Precio ($):").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        self.entry_precio = tk.Entry(self.frame_formulario)
        self.entry_precio.grid(row=3, column=1, padx=5, pady=5)

        #Stock
        tk.Label(self.frame_formulario, text="Stock Actual:").grid(row=4, column=0, padx=5, pady=5, sticky="e")
        self.entry_stock = tk.Entry(self.frame_formulario)
        self.entry_stock.grid(row=4, column=1, padx=5, pady=5)

        #Datos para los botones del frame
        self.frame_botones = tk.Frame(self.ventana)
        self.frame_botones.pack(pady=5)

        self.boton_agregar = tk.Button(
            self.frame_botones, text="Agregar Nuevo", width=15, bg="#d4edda", command=self.agregar_producto
        )
        self.boton_agregar.grid(row=0, column=0, padx=5)

        self.boton_editar = tk.Button(
            self.frame_botones, text="Guardar Cambios", width=15, bg="#fff3cd", command=self.editar_producto
        )
        self.boton_editar.grid(row=0, column=1, padx=5)

        self.boton_abastecer = tk.Button(
            self.frame_botones, text="Abastecer Stock", width=15, bg="#cce5ff", command=self.abastecer_stock
        )
        self.boton_abastecer.grid(row=0, column=2, padx=5)

        self.boton_limpiar = tk.Button(
            self.frame_botones, text="Limpiar Campos", width=15, command=self.limpiar_campos
        )
        self.boton_limpiar.grid(row=0, column=3, padx=5)

        #Datos para la tabla
        columnas = ("ID", "Nombre", "Descripción", "Precio", "Stock")
        self.tabla = ttk.Treeview(self.ventana, columns=columnas, show="headings", height=8)

        for columna in columnas:
            self.tabla.heading(columna, text=columna)
            self.tabla.column(columna, width=130, anchor="center")
        self.tabla.pack(pady=10)

        #Vincular evento para cargar datos al seleccionar fila muy importante para no volver a seleccionar
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar_fila)

        #Datos para el boton de eliminar
        self.boton_eliminar = tk.Button(
            self.ventana,
            text="Eliminar Producto Seleccionado",
            width=30,
            bg="#f8d7da",
            command=self.eliminar_producto
        )
        self.boton_eliminar.pack(pady=5)

        #Restricciones por tipo de usuario: Si es empleado, desactivar controles de escritura
        if self.usuario.get_tipo_usuario() != "Administrador":
            self.boton_agregar.config(state=tk.DISABLED)
            self.boton_editar.config(state=tk.DISABLED)
            self.boton_abastecer.config(state=tk.DISABLED)
            self.boton_eliminar.config(state=tk.DISABLED)
            tk.Label(self.ventana, text="* Modo Consulta: Permisos de edición restringidos al Admin.", fg="red").pack()
        self.cargar_productos()

    def centrar_ventana(self):
        self.ventana.update_idletasks()
        ancho = 750
        alto = 550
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
                    producto.get_descripcion(),
                    producto.get_precio(),
                    producto.get_stock()
                )
            )

    def seleccionar_fila(self, event):
        seleccion = self.tabla.selection()
        if not seleccion:
            return
        item = self.tabla.item(seleccion)
        valores = item["values"]

        self.limpiar_campos()
        self.entry_id.insert(0, valores[0])
        self.entry_nombre.insert(0, valores[1])
        self.entry_descripcion.insert(0, valores[2])
        self.entry_precio.insert(0, valores[3])
        self.entry_stock.insert(0, valores[4])
        
        #Bloquear campo ID si es edicion la seleccionada para mantener datos integros
        if self.usuario.get_tipo_usuario() == "Administrador":
            self.entry_id.config(state="readonly")

    def agregar_producto(self):
        try:
            id_producto = int(self.entry_id.get())
            #Validar que el ID ingresado no exista previamente
            if ProductoController.buscar_producto(id_producto) is not None:
                messagebox.showerror("Error", "El ID de producto ya existe.")
                return
            nombre = self.entry_nombre.get()
            descripcion = self.entry_descripcion.get()
            precio = float(self.entry_precio.get())
            stock = int(self.entry_stock.get())

            if not nombre or precio < 0 or stock < 0:
                raise Exception()

            ProductoController.agregar_producto(id_producto, nombre, descripcion, precio, stock)
            messagebox.showinfo("Éxito", "Producto agregado correctamente")
            self.limpiar_campos()
            self.cargar_productos()
        except:
            messagebox.showerror("Error", "Datos inválidos o campos vacíos.")

    def editar_producto(self):
        try:
            id_producto = int(self.entry_id.get())
            nombre = self.entry_nombre.get()
            descripcion = self.entry_descripcion.get()
            precio = float(self.entry_precio.get())
            stock = int(self.entry_stock.get())

            if not nombre or precio < 0 or stock < 0:
                raise Exception()

            ProductoController.editar_producto(id_producto, nombre, descripcion, precio, stock)
            messagebox.showinfo("Éxito", "Producto actualizado correctamente")
            self.limpiar_campos()
            self.cargar_productos()
        except:
            messagebox.showerror("Error", "No se pudo actualizar. Verifique los datos.")

    def abastecer_stock(self):
        try:
            id_producto = int(self.entry_id.get())
            p_actual = ProductoController.buscar_producto(id_producto)
            if not p_actual:
                messagebox.showwarning("Aviso", "Seleccione un producto válido de la tabla primero.")
                return
            
            #ventana interactiva para solicitar cantidad a sumar
            def confirmar_abastecimiento():
                try:
                    cantidad_a_sumar = int(entry_cantidad.get())
                    if cantidad_a_sumar <= 0:
                        raise Exception()
                    
                    nuevo_stock = p_actual.get_stock() + cantidad_a_sumar
                    ProductoController.actualizar_stock(id_producto, nuevo_stock)
                    messagebox.showinfo("Éxito", f"Se añadieron {cantidad_a_sumar} unidades.")
                    sub_ventana.destroy()
                    self.limpiar_campos()
                    self.cargar_productos()
                except:
                    messagebox.showerror("Error", "Ingrese una cantidad entera positiva válida.")

            sub_ventana = tk.Toplevel(self.ventana)
            sub_ventana.title("Abastecer")
            sub_ventana.geometry("250x150")
            self.centrar_subventana(sub_ventana, 250, 150)
            tk.Label(sub_ventana, text=f"Sumar stock a:\n{p_actual.get_nombre()}", font=("Arial", 10, "bold")).pack(pady=10)
            entry_cantidad = tk.Entry(sub_ventana, width=15)
            entry_cantidad.pack(pady=5)
            tk.Button(sub_ventana, text="Añadir al Stock", command=confirmar_abastecimiento, bg="#cce5ff").pack(pady=10)

        except:
            messagebox.showerror("Error", "Seleccione un producto de la tabla primero.")

    def eliminar_producto(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un producto")
            return

        item = self.tabla.item(seleccion)
        id_producto = item["values"][0]

        confirmacion = messagebox.askyesno("Confirmar", "¿Está seguro de eliminar este producto?")
        if confirmacion:
            ProductoController.eliminar_producto(id_producto)
            messagebox.showinfo("Éxito", "Producto eliminado")
            self.limpiar_campos()
            self.cargar_productos()

    def limpiar_campos(self):
        self.entry_id.config(state="normal")
        self.entry_id.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.entry_descripcion.delete(0, tk.END)
        self.entry_precio.delete(0, tk.END)
        self.entry_stock.delete(0, tk.END)

    def centrar_subventana(self, ventana, ancho, alto):
        ventana.update_idletasks()
        pantalla_ancho = ventana.winfo_screenwidth()
        pantalla_alto = ventana.winfo_screenheight()
        x = (pantalla_ancho // 2) - (ancho // 2)
        y = (pantalla_alto // 2) - (alto // 2)
        ventana.geometry(f"{ancho}x{alto}+{x}+{y}")