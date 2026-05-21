import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from controller.venta_controller import VentaController

class ReporteView:
    def __init__(self):
        self.ventana = tk.Toplevel()
        self.ventana.title("Auditoría: Historial y Reporte de Ventas")
        self.ventana.geometry("750x600")
        self.ventana.resizable(False, False)
        self.centrar_ventana()
        
        #Pestañas tipo notebook
        self.notebook = ttk.Notebook(self.ventana)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        #Crear contenedores de pestañas
        self.pestana_historial = tk.Frame(self.notebook)
        self.pestana_grafico = tk.Frame(self.notebook)
        self.notebook.add(self.pestana_historial, text=" Historial de Ventas ")
        self.notebook.add(self.pestana_grafico, text=" Reporte de Usuarios (Rendimiento) ")

        #Configurar cada pestaña
        self.configurar_pestana_historial()
        self.configurar_pestana_reporte_usuarios()

    def centrar_ventana(self):
        self.ventana.update_idletasks()
        ancho = 750
        alto = 600
        pantalla_ancho = self.ventana.winfo_screenwidth()
        pantalla_alto = self.ventana.winfo_screenheight()
        x = (pantalla_ancho // 2) - (ancho // 2)
        y = (pantalla_alto // 2) - (alto // 2)
        self.ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

    def configurar_pestana_historial(self):
        #Pestaña 1: Historial y detalles
        tk.Label(
            self.pestana_historial, text="HISTORIAL GENERAL DE TRANSACCIONES", font=("Arial", 12, "bold")
        ).pack(pady=10)

        #Tabla Ventas Cabecera
        columnas_v = ("ID Venta", "Fecha / Hora", "Total Neto ($)", "ID Cajero")
        self.tabla_ventas = ttk.Treeview(self.pestana_historial, columns=columnas_v, show="headings", height=8)
        for col in columnas_v:
            self.tabla_ventas.heading(col, text=col)
            self.tabla_ventas.column(col, width=160, anchor="center")
        self.tabla_ventas.pack(pady=5)
        self.tabla_ventas.bind("<<TreeviewSelect>>", self.cargar_detalles_asociados)

        #Tabla Detalles Desglosados
        tk.Label(
            self.pestana_historial, text="Desglose de Productos en la Venta Seleccionada", font=("Arial", 10, "italic"), fg="blue"
        ).pack(pady=5)

        columnas_d = ("ID Detalle", "Producto", "Cantidad", "Subtotal ($)")
        self.tabla_detalles = ttk.Treeview(self.pestana_historial, columns=columnas_d, show="headings", height=6)
        for col in columnas_d:
            self.tabla_detalles.heading(col, text=col)
            self.tabla_detalles.column(col, width=160, anchor="center")
        self.tabla_detalles.pack(pady=5)
        self.cargar_historial_ventas()

    def cargar_historial_ventas(self):
        for fila in self.tabla_ventas.get_children():
            self.tabla_ventas.delete(fila)
        
        ventas = VentaController.obtain_historial_completo() if hasattr(VentaController, 'obtain_historial_completo') else VentaController.obtener_historial_completo()
        for v in ventas:
            self.tabla_ventas.insert(
                "",
                tk.END,
                values=(v.get_id_venta(), v.get_fecha(), f"${v.get_total():.2f}", v.get_id_usuario())
            )

    def cargar_detalles_asociados(self, event):
        for fila in self.tabla_detalles.get_children():
            self.tabla_detalles.delete(fila)
            
        seleccion = self.tabla_ventas.selection()
        if not seleccion:
            return
        
        item = self.tabla_ventas.item(seleccion)
        id_venta = item["values"][0]
        
        detalles = VentaController.obtener_detalles_de_venta(id_venta)
        for d in detalles:
            self.tabla_detalles.insert(
                "",
                tk.END,
                values=(d["id_detalle"], d["producto"], d["cantidad"], f"${d["subtotal"]:.2f}")
            )

    #Pestaña 2: Saber quien vendio mas
    def configurar_pestana_reporte_usuarios(self):
        tk.Label(
            self.pestana_grafico, text="RANKING ACUMULADO: ¿CUÁL USUARIO VENDIÓ MÁS?", font=("Arial", 12, "bold")
        ).pack(pady=15)

        columnas_r = ("Posición", "Nombre de Usuario", "Total Facturado Neto ($)")
        self.tabla_reporte = ttk.Treeview(self.pestana_grafico, columns=columnas_r, show="headings", height=10)
        
        for col in columnas_r:
            self.tabla_reporte.heading(col, text=col)
            self.tabla_reporte.column(col, width=200, anchor="center")
        self.tabla_reporte.pack(pady=10)
        
        tk.Button(
            self.pestana_grafico, text="Actualizar Métricas", width=20, bg="#cce5ff", command=self.cargar_metricas_usuarios
        ).pack(pady=10)

        self.cargar_metricas_usuarios()

    def cargar_metricas_usuarios(self):
        for fila in self.tabla_reporte.get_children():
            self.tabla_reporte.delete(fila)
            
        ranking = VentaController.obtener_reporte_ventas_por_usuario()
        for i, (usuario, total) in enumerate(ranking, start=1):
            medalla = f"🥇 {i}" if i == 1 else f"🥈 {i}" if i == 2 else str(i)
            self.tabla_reporte.insert(
                "",
                tk.END,
                values=(medalla, usuario, f"${total:.2f}")
            )