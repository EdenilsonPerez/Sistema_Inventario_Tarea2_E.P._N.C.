from model.usuario import Usuario
from utils.json_util import JsonUtil

class UsuarioDAO:
    RUTA_ARCHIVO = "data/usuarios.json"

    @classmethod
    def obtener_usuarios(cls):
        """
        Obtiene todos los usuarios del archivo JSON.
        """
        datos = JsonUtil.leer_json(cls.RUTA_ARCHIVO)
        usuarios = []

        for usuario in datos:
            nuevo_usuario = Usuario(
                usuario["id_usuario"],
                usuario["usuario"],
                usuario["contrasena"],
                usuario["tipo_usuario"]
            )
            usuarios.append(nuevo_usuario)
        return usuarios

    @classmethod
    def guardar_usuarios(cls, lista_usuarios):
        """
        Guarda todos los usuarios en el JSON.
        """

        datos = []
        for usuario in lista_usuarios:
            datos.append(usuario.to_dict())
        JsonUtil.guardar_json(cls.RUTA_ARCHIVO, datos)

    @classmethod
    def agregar_usuario(cls, usuario):
        """
        Agrega un nuevo usuario.
        """
        usuarios = cls.obtener_usuarios()
        usuarios.append(usuario)
        cls.guardar_usuarios(usuarios)

    @classmethod
    def validar_login(cls, nombre_usuario, contrasena):
        """
        Valida usuario y contraseña.
        """
        usuarios = cls.obtener_usuarios()

        for usuario in usuarios:
            if (
                usuario.get_usuario() == nombre_usuario
                and
                usuario.get_contrasena() == contrasena
            ):
                return usuario
        return None