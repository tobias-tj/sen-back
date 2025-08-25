from ..datasources.usuario_datasource import UsuarioDataSource

class UsuarioRepository:
    def __init__(self):
        self.datasource = UsuarioDataSource()

    def registrar(self, nombre, email, password, rol_id):
        # Verificar si ya existe
        if self.datasource.obtener_por_email(email):
            return None, "El email ya está registrado"

        usuario = self.datasource.crear_usuario(nombre, email, password, rol_id)
        return usuario, None

    def obtener_por_email(self, email):
        return self.datasource.obtener_por_email(email)

    def listar(self):
        return self.datasource.listar_usuarios()

    def login(self, email, password):
        usuario = self.datasource.validar_credenciales(email, password)
        if usuario:
            return usuario, None
        return None, "Credenciales inválidas"
