"""
gui.py
Gestión de ventanas y diálogos con tkinter.
"""

import tkinter as tk
from tkinter import filedialog, messagebox


# Extensiones aceptadas por categoría para el filtro del diálogo.
FILTROS_IMAGEN = [
    ("Imágenes", "*.jpg *.jpeg *.png"),
    ("JPEG",     "*.jpg *.jpeg"),
    ("PNG",      "*.png"),
    ("Todos",    "*.*"),
]


def _root_oculto() -> tk.Tk:
    """Crea y oculta la ventana raíz de tkinter (necesaria para los diálogos)."""
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    return root


def pedir_archivo_imagen() -> str | None:
    """
    Abre un diálogo para que el usuario seleccione una imagen.

    Returns:
        Ruta completa al archivo seleccionado, o None si canceló.
    """
    root = _root_oculto()
    ruta = filedialog.askopenfilename(
        title="Selecciona la imagen a convertir",
        filetypes=FILTROS_IMAGEN,
    )
    root.destroy()
    return ruta if ruta else None


def mostrar_exito(ruta_destino: str) -> None:
    """Muestra una notificación de conversión exitosa."""
    root = _root_oculto()
    messagebox.showinfo(
        "Conversión completada",
        f"Archivo guardado en:\n{ruta_destino}",
    )
    root.destroy()


def mostrar_error(mensaje: str) -> None:
    """Muestra una notificación de error."""
    root = _root_oculto()
    messagebox.showerror("Error en la conversión", mensaje)
    root.destroy()
