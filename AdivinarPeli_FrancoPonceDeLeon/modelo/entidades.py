from dataclasses import dataclass
from datetime import datetime
@dataclass
class Pelicula:
    id: int
    nombre : str
    categoria : str

@dataclass
class Pista:
    id: int
    id_pelicula : int
    texto : str

@dataclass
class Usuario:
    id: int
    nombre : str


@dataclass
class Partida:
    id: int
    id_usuario : int
    id_pelicula : int
    puntuacion : int
