import sqlite3

class BaseDatos:
    def __init__(self, nombre_db="juego_adivina_pelicula.db"):
        self.nombre_db = nombre_db
        self.conexion = None

    def conectar(self):
        self.conexion = sqlite3.connect(self.nombre_db)
        self.conexion.row_factory = sqlite3.Row


    def cerrar_conexion(self):
        if self.conexion:
            self.conexion.close()


    def crear_tablas(self):
        cursor = self.conexion.cursor()

        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS usuario (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nombre TEXT NOT NULL
                    );
                """)

        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS pelicula (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nombre TEXT NOT NULL,
                        categoria TEXT
                    );
                """)

        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS pista (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        id_pelicula INTEGER NOT NULL,
                        texto TEXT NOT NULL,
                        FOREIGN KEY (id_pelicula) REFERENCES pelicula(id)
                    );
                """)

        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS partida (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        id_usuario INTEGER NOT NULL,
                        id_pelicula INTEGER NOT NULL,
                        puntuacion INTEGER NOT NULL,               
                        FOREIGN KEY (id_usuario) REFERENCES usuario(id),
                        FOREIGN KEY (id_pelicula) REFERENCES pelicula(id)
                    );
                """)

        self.conexion.commit()