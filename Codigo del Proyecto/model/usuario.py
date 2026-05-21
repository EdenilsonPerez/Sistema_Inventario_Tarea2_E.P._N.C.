class Usuario:

    def __init__(self, id_usuario, usuario, contrasena, tipo_usuario):
        self._id_usuario = id_usuario
        self._usuario = usuario
        self._contrasena = contrasena
        self._tipo_usuario = tipo_usuario

    #Sus respectivos getters
    def get_id_usuario(self):
        return self._id_usuario

    def get_usuario(self):
        return self._usuario

    def get_contrasena(self):
        return self._contrasena

    def get_tipo_usuario(self):
        return self._tipo_usuario

    #Sus respectivos setters
    def set_usuario(self, usuario):
        self._usuario = usuario

    def set_contrasena(self, contrasena):
        self._contrasena = contrasena

    def set_tipo_usuario(self, tipo_usuario):
        self._tipo_usuario = tipo_usuario

    #Convertir la infomacion para diccionario
    def to_dict(self):
        return {
            "id_usuario": self._id_usuario,
            "usuario": self._usuario,
            "contrasena": self._contrasena,
            "tipo_usuario": self._tipo_usuario
        }