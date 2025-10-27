import tkinter as tk
from tkinter import ttk

class VentanaPrincipal(tk.Tk):


    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador
        self.title("Adivina la Película 🎬")
        self.geometry("400x300")
        self.config(bg="#1e1e2f")

        self._crear_interfaz()

    def _crear_interfaz(self):
        titulo = tk.Label(self, text="🎬 Adivina la Película 🎬", font=("Arial", 18, "bold"), bg="#1e1e2f", fg="white")
        titulo.pack(pady=20)

        tk.Label(self, text="Nombre de usuario:", bg="#1e1e2f", fg="white").pack(pady=5)
        self.entrada_usuario = tk.Entry(self, font=("Arial", 12))
        self.entrada_usuario.pack(pady=5)

        boton_jugar = ttk.Button(self, text="Iniciar Juego", command=self._iniciar_juego)
        boton_jugar.pack(pady=10)

        boton_historial = ttk.Button(self, text="Ver Puntuaciones", command=self._abrir_puntuaciones)
        boton_historial.pack(pady=5)

        boton_salir = ttk.Button(self, text="Salir", command=self.quit)
        boton_salir.pack(pady=20)

    def _iniciar_juego(self):
        nombre = self.entrada_usuario.get().strip()
        if nombre:
            self.controlador.iniciar_juego(nombre)
        else:
            tk.messagebox.showwarning("Atención", "Debe ingresar un nombre de usuario.")

    def _abrir_puntuaciones(self):
        self.controlador.mostrar_puntuaciones()
