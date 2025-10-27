from .entidades import Pelicula, Pista, Usuario, Partida
import random

class RepositorioPelicula:
    def __init__(self, conexion):
        self.conexion = conexion

    def obtener_todas(self):
        cursor = self.conexion.cursor()
        cursor.execute("SELECT * FROM pelicula")
        return [Pelicula(**dict(row)) for row in cursor.fetchall()]

    def obtener_por_id(self, id_pelicula):
        cursor = self.conexion.cursor()
        cursor.execute("SELECT * FROM pelicula WHERE id = ?", (id_pelicula,))
        row = cursor.fetchone()
        return Pelicula(**dict(row)) if row else None

    def obtener_aleatoria(self):
        cursor = self.conexion.cursor()
        cursor.execute("SELECT * FROM pelicula")
        peliculas = [Pelicula(**dict(row)) for row in cursor.fetchall()]
        return random.choice(peliculas) if peliculas else None


class RepositorioPista:
    def __init__(self, conexion):
        self.conexion = conexion

    def obtener_por_pelicula(self, id_pelicula):
        cursor = self.conexion.cursor()
        cursor.execute("SELECT * FROM pista WHERE id_pelicula = ?", (id_pelicula,))
        return [Pista(**dict(row)) for row in cursor.fetchall()]


class RepositorioUsuario:
    def __init__(self, conexion):
        self.conexion = conexion

    def crear_usuario(self, nombre):
        cursor = self.conexion.cursor()
        cursor.execute("INSERT INTO usuario (nombre) VALUES (?)", (nombre,))
        self.conexion.commit()
        return cursor.lastrowid

    def obtener_por_nombre(self, nombre):
        cursor = self.conexion.cursor()
        cursor.execute("SELECT * FROM usuario WHERE nombre = ?", (nombre,))
        row = cursor.fetchone()
        return Usuario(**dict(row)) if row else None


class RepositorioPartida:
    def __init__(self, conexion):
        self.conexion = conexion

    def guardar_partida(self, id_usuario, id_pelicula, puntuacion):
        cursor = self.conexion.cursor()
        cursor.execute("""
            INSERT INTO partida (id_usuario, id_pelicula, puntuacion)
            VALUES (?, ?, ?)
        """, (id_usuario, id_pelicula, puntuacion))
        self.conexion.commit()

    def obtener_historial(self, id_usuario):
        cursor = self.conexion.cursor()
        cursor.execute("""
            SELECT id, id_usuario, id_pelicula, puntuacion
            FROM partida
            WHERE id_usuario = ?
            ORDER BY id DESC
        """, (id_usuario,))
        return [Partida(**dict(row)) for row in cursor.fetchall()]

