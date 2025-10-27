import tkinter as tk
from tkinter import ttk

class TablaPuntuaciones(tk.Frame):
    """
    Tabla simple para mostrar listas de puntuaciones (historial o global).
    """

    def __init__(self, master, datos):
        super().__init__(master, bg="#1e1e2f")

        columnas = list(datos[0].keys()) if datos else ["pelicula", "puntuacion"]
        self.tree = ttk.Treeview(self, columns=columnas, show="headings")

        for col in columnas:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, anchor="center")

        for fila in datos:
            self.tree.insert("", "end", values=list(fila.values()))

        self.tree.pack(fill="x", expand=True)
