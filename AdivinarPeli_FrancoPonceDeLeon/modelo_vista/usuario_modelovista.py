from modelo.repositorio import RepositorioUsuario

class UsuarioModeloVista:


    def __init__(self, conexion):
        self.conexion = conexion
        self.repo_usuarios = RepositorioUsuario(conexion)

    def iniciar_sesion(self, nombre):
        return self.repo_usuarios.obtener_por_nombre(nombre)

    def registrar_usuario(self, nombre):
        id_usuario = self.repo_usuarios.crear_usuario(nombre)
        return self.repo_usuarios.obtener_por_nombre(nombre)
