import tkinter as tk
from tkinter import messagebox
from controller.login_controller import LoginController
from view.menu_view import MenuView

class LoginView:
    def __init__(self):

        #Datos para la ventana del login
        self.ventana = tk.Tk()
        self.ventana.title("Login - Inventario de Bebidas")
        self.ventana.geometry("400x300")
        self.ventana.resizable(False, False)
        self.centrar_ventana()

        #Titulo
        self.label_titulo = tk.Label(
            self.ventana,
            text="INICIO DE SESIÓN",
            font=("Arial", 16, "bold")
        )
        self.label_titulo.pack(pady=20)

        #Usuario
        self.label_usuario = tk.Label(
            self.ventana,
            text="Usuario:"
        )
        self.label_usuario.pack()

        self.entry_usuario = tk.Entry(
            self.ventana,
            width=30
        )
        self.entry_usuario.pack(pady=5)

        #Contra
        self.label_contrasena = tk.Label(
            self.ventana,
            text="Contraseña:"
        )
        self.label_contrasena.pack()

        self.entry_contrasena = tk.Entry(
            self.ventana,
            width=30,
            show="*"
        )

        self.entry_contrasena.pack(pady=5)

        #Inicio de sesion
        self.boton_login = tk.Button(
            self.ventana,
            text="Iniciar Sesión",
            width=20,
            bg="#d1ecf1",
            command=self.iniciar_sesion
        )
        self.boton_login.pack(pady=20)

        self.ventana.mainloop()

    #Para cerrar la ventana
    def centrar_ventana(self):
        self.ventana.update_idletasks()
        ancho = 400
        alto = 300
        pantalla_ancho = self.ventana.winfo_screenwidth()
        pantalla_alto = self.ventana.winfo_screenheight()
        x = (pantalla_ancho // 2) - (ancho // 2)
        y = (pantalla_alto // 2) - (alto // 2)
        self.ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

    #Funcion del inicio de sesion
    def iniciar_sesion(self):
        usuario = self.entry_usuario.get()
        contrasena = self.entry_contrasena.get()
        usuario_validado = LoginController.iniciar_sesion(
            usuario,
            contrasena
        )

        if usuario_validado:
            self.ventana.destroy()
            MenuView(usuario_validado)
        else:
            messagebox.showerror(
                "Error",
                "Usuario o contraseña incorrectos"
            )