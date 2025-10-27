from modelo.base_datos import BaseDatos

def inicializar_bd():
    bd = BaseDatos()
    bd.conectar()
    bd.crear_tablas()
    cursor = bd.conexion.cursor()
    print("🗑️ Borrando tablas anteriores...")
    cursor.execute("DROP TABLE IF EXISTS partida;")
    cursor.execute("DROP TABLE IF EXISTS pista;")
    cursor.execute("DROP TABLE IF EXISTS pelicula;")
    cursor.execute("DROP TABLE IF EXISTS usuario;")
    bd.conexion.commit()

    print("🧱 Creando tablas nuevamente...")
    bd.crear_tablas()



    peliculas = [
        {"nombre": "El Señor de los Anillos", "categoria": "Fantasia"},
        {"nombre": "Avatar", "categoria": "Ciencia Ficción"},
        {"nombre": "Titanic", "categoria": "Romance"},
        {"nombre": "Breaking Bad", "categoria": "Serie"},
        {"nombre": "Juego de Tronos", "categoria": "Serie"},
        {"nombre": "Spider Man", "categoria": "Accion"}
    ]

    for p in peliculas:
        cursor.execute("SELECT id FROM pelicula WHERE nombre = ?", (p["nombre"],))
        if not cursor.fetchone():
            cursor.execute("INSERT INTO pelicula (nombre, categoria) VALUES (?, ?)", (p["nombre"], p["categoria"]))

    bd.conexion.commit()


    pistas = {
        "El Señor de los Anillos": [
            "Un anillo poderoso.",
            "💍🗻🧙‍♂️",
            "Un viaje a Mordor.",
            "Personajes como Frodo y Gandalf."
        ],
        "Avatar": [
            "Planeta Pandora.",
            "🌍💙⚔️",
            "Los Na'vi.",
            "Avatar humanoide azul."
        ],
        "Titanic": [
            "Barco famoso que se hunde.",
            "🚢💔🎶",
            "Historia de amor prohibido.",
            "Jack y Rose son los protagonistas."
        ],
        "Breaking Bad": [
            "Serie sobre un profesor de química.",
            "🧪💰😈",
            "Se convierte en fabricante de metanfetamina.",
            "Walter White es el protagonista."
        ],
        "Juego de Tronos": [
            "Serie de fantasía con varias familias.",
            "⚔️👑🐉",
            "El Trono de Hierro es el objetivo.",
            "Dragones y guerras por el poder."
        ],

        "Spider Man": [
            "El abuelo Ben",
            "🕷️🕸️💥",
            "Un gran poder colleva una gran responsabilidad ",
            "Su nombre es Peter Parker"
        ]
    }

    for nombre_pelicula, lista_pistas in pistas.items():
        cursor.execute("SELECT id FROM pelicula WHERE nombre = ?", (nombre_pelicula,))
        fila = cursor.fetchone()
        if fila:
            id_pelicula = fila["id"]
            for pista_texto in lista_pistas:
                cursor.execute(
                    "SELECT id FROM pista WHERE id_pelicula = ? AND texto = ?",
                    (id_pelicula, pista_texto)
                )
                if not cursor.fetchone():
                    cursor.execute(
                        "INSERT INTO pista (id_pelicula, texto) VALUES (?, ?)",
                        (id_pelicula, pista_texto)
                    )

    bd.conexion.commit()
    bd.cerrar_conexion()
    print("Base de datos inicializada con películas y pistas ✅")


if __name__ == "__main__":
    inicializar_bd()
