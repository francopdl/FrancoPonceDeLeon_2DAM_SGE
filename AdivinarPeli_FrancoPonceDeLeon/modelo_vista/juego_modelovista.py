from modelo.repositorio import RepositorioPelicula, RepositorioPista, RepositorioPartida
from random import shuffle

class JuegoModeloVista:

    def __init__(self, conexion, usuario):
        self.conexion = conexion
        self.usuario = usuario
        self.repo_peliculas = RepositorioPelicula(conexion)
        self.repo_pistas = RepositorioPista(conexion)
        self.repo_partidas = RepositorioPartida(conexion)

        self.pelicula_actual = None
        self.pistas_disponibles = []
        self.pistas_mostradas = []
        self.puntuacion = 30
        self.juego_terminado = False

    def iniciar_partida(self):

        self.pelicula_actual = self.repo_peliculas.obtener_aleatoria()
        if not self.pelicula_actual:
            raise Exception("No hay películas disponibles en la base de datos.")

        self.pistas_disponibles = self.repo_pistas.obtener_por_pelicula(self.pelicula_actual.id)
        shuffle(self.pistas_disponibles)
        self.pistas_mostradas = []
        self.puntuacion = 30
        self.juego_terminado = False

    def pedir_pista(self):

        if not self.pistas_disponibles:
            return "No hay más pistas disponibles."

        pista = self.pistas_disponibles.pop()
        self.pistas_mostradas.append(pista)

        # Resta puntos (por ejemplo, -5 por pista)
        self.puntuacion = max(0, self.puntuacion - 5)
        return pista.texto

    def verificar_respuesta(self, respuesta):

        if not self.pelicula_actual:
            return False

        if respuesta.strip().lower() == self.pelicula_actual.nombre.strip().lower():
            self.guardar_resultado()
            self.juego_terminado = True
            return True
        return False

    def guardar_resultado(self):

        if self.usuario and self.pelicula_actual:
            self.repo_partidas.guardar_partida(
                id_usuario=self.usuario.id,
                id_pelicula=self.pelicula_actual.id,
                puntuacion=self.puntuacion
            )

    def obtener_puntuacion(self):

        return self.puntuacion
