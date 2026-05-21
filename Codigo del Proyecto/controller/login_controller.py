from dao.usuario_dao import UsuarioDAO

class LoginController:

    @staticmethod
    def iniciar_sesion(usuario, contrasena):
        """
        Valida el acceso al sistema.
        """
        usuario_encontrado = UsuarioDAO.validar_login(
            usuario,
            contrasena
        )
        return usuario_encontrado