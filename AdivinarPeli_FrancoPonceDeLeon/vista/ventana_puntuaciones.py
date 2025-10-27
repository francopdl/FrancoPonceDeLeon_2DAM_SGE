import tkinter as tk
from tkinter import ttk
from vista.componentes.tabla_puntuaciones import TablaPuntuaciones

class VentanaPuntuaciones(tk.Toplevel):


    def __init__(self, controlador, usuario, historial, mejores):
        super().__init__()
        self.title("Historial de Puntuaciones")
        self.geometry("600x400")
        self.config(bg="#1e1e2f")

        lbl_usuario = tk.Label(self, text=f"Historial de {usuario.nombre}", bg="#1e1e2f", fg="white", font=("Arial", 14, "bold"))
        lbl_usuario.pack(pady=10)

        tabla_historial = TablaPuntuaciones(self, historial)
        tabla_historial.pack(pady=10, fill="x")

        lbl_mejores = tk.Label(self, text="🏆 Mejores puntuaciones globales", bg="#1e1e2f", fg="white", font=("Arial", 13))
        lbl_mejores.pack(pady=10)

        tabla_mejores = TablaPuntuaciones(self, mejores)
        tabla_mejores.pack(pady=10, fill="x")

        ttk.Button(self, text="Cerrar", command=self.destroy).pack(pady=20)
