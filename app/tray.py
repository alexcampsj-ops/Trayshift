"""
tray.py
Icono en la bandeja del sistema y menú contextual.
"""

import threading
from pathlib import Path

import pystray
from PIL import Image

from app.converter import FORMATOS_IMAGEN, convertir_imagen
from app.gui import mostrar_error, mostrar_exito, pedir_archivo_imagen

# Ruta al icono de la bandeja.
ICONO = Path(__file__).parent.parent / "assets" / "icon.png"


def _accion_convertir(formato_destino: str) -> None:
    """
    Flujo completo al seleccionar un formato destino en el menú:
    1. Pide al usuario que seleccione un archivo.
    2. Convierte la imagen.
    3. Muestra el resultado.
    """
    ruta = pedir_archivo_imagen()
    if ruta is None:
        return  # El usuario canceló el diálogo.

    try:
        ruta_destino = convertir_imagen(ruta, formato_destino)
        mostrar_exito(str(ruta_destino))
    except Exception as e:
        mostrar_error(str(e))


def _crear_menu() -> pystray.Menu:
    """Construye el menú contextual de la bandeja con submenús por categoría."""

    # Submenú IMAGEN: una entrada por cada formato soportado.
    items_imagen = [
        pystray.MenuItem(
            formato,
            # Lambda con valor por defecto para capturar la variable del bucle.
            lambda _, f=formato: threading.Thread(
                target=_accion_convertir, args=(f,), daemon=True
            ).start(),
        )
        for formato in FORMATOS_IMAGEN
    ]

    return pystray.Menu(
        pystray.MenuItem("Imagen", pystray.Menu(*items_imagen)),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem("Salir", lambda icon, _: icon.stop()),
    )


def iniciar_bandeja() -> None:
    """Carga el icono y arranca el loop de la bandeja del sistema."""
    imagen = Image.open(ICONO)
    icono = pystray.Icon(
        name="Trayshift",
        icon=imagen,
        title="Trayshift",
        menu=_crear_menu(),
    )
    icono.run()
