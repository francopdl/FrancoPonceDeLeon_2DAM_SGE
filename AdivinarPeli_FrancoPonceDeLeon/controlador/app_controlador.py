import tkinter as tk
from tkinter import messagebox

from modelo.base_datos import BaseDatos
from modelo_vista.usuario_modelovista import UsuarioModeloVista
from modelo_vista.juego_modelovista import JuegoModeloVista
from modelo_vista.puntuaciones_modelovista import PuntuacionesModeloVista

from vista.ventana_principal import VentanaPrincipal
from vista.ventana_juego import VentanaJuego
from vista.ventana_puntuaciones import VentanaPuntuaciones


class AppControlador:
    """
    Controlador principal de la aplicación.
    Gestiona la base de datos, usuarios, ventanas y flujo general del juego.
    """

    def __init__(self):
        # Inicializar base de datos
        self.bd = BaseDatos()
        self.bd.conectar()
        self.bd.crear_tablas()

        # Inicializar lógica de usuarios y puntuaciones
        self.usuario_vm = UsuarioModeloVista(self.bd.conexion)
        self.puntuaciones_vm = PuntuacionesModeloVista(self.bd.conexion)

        # Variables de sesión
        self.usuario = None
        self.juego_vm = None
        self.ventana_principal = None

    # -----------------------------------------------------
    # Inicio del programa
    # -----------------------------------------------------
    def iniciar_aplicacion(self):
        """Muestra la ventana principal y arranca el loop."""
        self.ventana_principal = VentanaPrincipal(self)
        self.ventana_principal.mainloop()

    # -----------------------------------------------------
    # Control de usuario
    # -----------------------------------------------------
    def iniciar_juego(self, nombre_usuario):
        """Registra o inicia sesión y abre la ventana del juego."""
        usuario = self.usuario_vm.iniciar_sesion(nombre_usuario)
        if not usuario:
            usuario = self.usuario_vm.registrar_usuario(nombre_usuario)
        self.usuario = usuario

        try:
            self.juego_vm = JuegoModeloVista(self.bd.conexion, usuario)
            self.juego_vm.iniciar_partida()
            VentanaJuego(self, usuario)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo iniciar el juego: {e}")

    # -----------------------------------------------------
    # Lógica del juego
    # -----------------------------------------------------
    def obtener_pista(self):
        """Solicita una nueva pista al ViewModel."""
        if self.juego_vm:
            return self.juego_vm.pedir_pista()
        return "No hay juego activo."

    def comprobar_respuesta(self, respuesta):
        """Verifica si la respuesta es correcta."""
        if self.juego_vm:
            return self.juego_vm.verificar_respuesta(respuesta)
        return False

    def obtener_puntuacion(self):
        """Devuelve la puntuación actual."""
        if self.juego_vm:
            return self.juego_vm.obtener_puntuacion()
        return 0

    # -----------------------------------------------------
    # Ventana de puntuaciones
    # -----------------------------------------------------
    def mostrar_puntuaciones(self):
        """Abre la ventana con el historial y las mejores puntuaciones."""
        if not self.usuario:
            messagebox.showwarning("Atención", "Debe iniciar sesión primero.")
            return

        historial = self.puntuaciones_vm.obtener_historial_usuario(self.usuario.id)
        mejores = self.puntuaciones_vm.obtener_mejores_puntuaciones()
        VentanaPuntuaciones(self, self.usuario, historial, mejores)

    # -----------------------------------------------------
    # Cierre de aplicación
    # -----------------------------------------------------
    def cerrar_aplicacion(self):
        """Cierra la base de datos y termina el programa."""
        self.bd.cerrar_conexion()
        if self.ventana_principal:
            self.ventana_principal.quit()
