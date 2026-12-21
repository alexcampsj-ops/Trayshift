"""
gui.py
Gestión de ventanas y diálogos con tkinter.
"""

import tkinter as tk
from tkinter import filedialog, messagebox

from app.i18n import t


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
        title=t("dialogo_titulo"),
        filetypes=[
            (t("filtro_imagenes"), "*.jpg *.jpeg *.png"),
            ("JPEG",               "*.jpg *.jpeg"),
            ("PNG",                "*.png"),
            (t("filtro_todos"),    "*.*"),
        ],
    )
    root.destroy()
    return ruta if ruta else None


def mostrar_exito(ruta_destino: str) -> None:
    """Muestra una notificación de conversión exitosa."""
    root = _root_oculto()
    messagebox.showinfo(
        t("exito_titulo"),
        t("exito_mensaje", ruta=ruta_destino),
    )
    root.destroy()


def mostrar_error(mensaje: str) -> None:
    """Muestra una notificación de error."""
    root = _root_oculto()
    messagebox.showerror(t("error_titulo"), mensaje)
    root.destroy()


def preguntar_actualizacion(version_nueva: str) -> bool:
    """
    Muestra un pop-up preguntando si el usuario desea actualizar.

    Returns:
        True si el usuario acepta, False si cancela.
    """
    root = _root_oculto()
    respuesta = messagebox.askyesno(
        t("update_titulo"),
        t("update_mensaje", version=version_nueva),
    )
    root.destroy()
    return respuesta


def mostrar_sin_novedades(version_actual: str) -> None:
    """Informa al usuario que ya tiene la última versión instalada."""
    root = _root_oculto()
    messagebox.showinfo(
        t("sin_novedades_titulo"),
        t("sin_novedades_msg", version=version_actual),
    )
    root.destroy()
