import tkinter as tk
from tkinter import ttk, messagebox

class VentanaJuego(tk.Toplevel):
    def __init__(self, controlador, usuario):
        super().__init__()
        self.controlador = controlador
        self.usuario = usuario
        self.title("Adivina la Película - En Juego")
        self.geometry("500x450")
        self.config(bg="#202040")

        self._crear_interfaz()
        self.pistas_mostradas = []

    def _crear_interfaz(self):
        lbl_usuario = tk.Label(self, text=f"Jugador: {self.usuario.nombre}", bg="#202040", fg="white", font=("Arial", 10))
        lbl_usuario.pack(anchor="ne", padx=10, pady=5)

        self.puntuacion_texto = tk.StringVar(value="Puntos: 30")
        lbl_puntuacion = tk.Label(self, textvariable=self.puntuacion_texto, bg="#202040", fg="white", font=("Arial", 12))
        lbl_puntuacion.pack(pady=5)

        frame_pistas = tk.LabelFrame(self, text="Pistas", bg="#202040", fg="white", font=("Arial", 12))
        frame_pistas.pack(padx=20, pady=10, fill="both", expand=True)

        self.txt_pistas = tk.Text(frame_pistas, height=10, wrap="word", bg="#202040", fg="white", font=("Arial", 11))
        self.txt_pistas.pack(pady=10, fill="both", expand=True)
        self.txt_pistas.configure(state="disabled")  # Deshabilitamos edición manual

        self.entrada_respuesta = tk.Entry(self, font=("Arial", 12))
        self.entrada_respuesta.pack(pady=5)

        btn_pista = ttk.Button(self, text="Pedir Pista", command=self._pedir_pista)
        btn_pista.pack(pady=5)

        btn_comprobar = ttk.Button(self, text="Comprobar Respuesta", command=self._verificar_respuesta)
        btn_comprobar.pack(pady=5)

    def _pedir_pista(self):
        pista = self.controlador.obtener_pista()
        self.pistas_mostradas.append(pista)
        self.txt_pistas.configure(state="normal")
        self.txt_pistas.insert("end", f"- {pista}\n")
        self.txt_pistas.configure(state="disabled")
        self._actualizar_puntuacion()

    def _verificar_respuesta(self):
        respuesta = self.entrada_respuesta.get()
        acierto = self.controlador.comprobar_respuesta(respuesta)

        if acierto:
            messagebox.showinfo("¡Correcto!", "¡Has adivinado la película!")
            self.destroy()
        else:
            messagebox.showwarning("Incorrecto", "No es la respuesta correcta.")
        self._actualizar_puntuacion()

    def _actualizar_puntuacion(self):
        puntos = self.controlador.obtener_puntuacion()
        self.puntuacion_texto.set(f"Puntos: {puntos}")
