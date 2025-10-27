from modelo.repositorio import RepositorioPartida, RepositorioPelicula

class PuntuacionesModeloVista:

    def __init__(self, conexion):
        self.conexion = conexion
        self.repo_partidas = RepositorioPartida(conexion)
        self.repo_peliculas = RepositorioPelicula(conexion)

    def obtener_historial_usuario(self, id_usuario):
        partidas = self.repo_partidas.obtener_historial(id_usuario)
        historial = []

        for partida in partidas:
            pelicula = self.repo_peliculas.obtener_por_id(partida.id_pelicula)
            historial.append({
                "pelicula": pelicula.nombre if pelicula else "Desconocida",
                "puntuacion": partida.puntuacion
            })
        return historial

    def obtener_mejores_puntuaciones(self, limite=10):
        cursor = self.conexion.cursor()
        cursor.execute("""
            SELECT u.nombre AS usuario, p.nombre AS pelicula, pa.puntuacion
            FROM partida pa
            JOIN usuario u ON pa.id_usuario = u.id
            JOIN pelicula p ON pa.id_pelicula = p.id
            ORDER BY pa.puntuacion DESC
            LIMIT ?
        """, (limite,))
        return [dict(row) for row in cursor.fetchall()]
