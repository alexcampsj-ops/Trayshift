"""
converter.py
Lógica de conversión de archivos de imagen.
Actualmente soporta: JPEG ↔ PNG
"""

from pathlib import Path
from PIL import Image


# Formatos soportados por categoría.
# Clave: nombre que se muestra en el menú.
# Valor: extensión de salida que usa Pillow.
FORMATOS_IMAGEN = {
    "PNG":  "PNG",
    "JPEG": "JPEG",
}


def convertir_imagen(origen: str, formato_destino: str) -> Path:
    """
    Convierte una imagen al formato indicado.

    Args:
        origen:          Ruta completa al archivo de origen.
        formato_destino: Clave de FORMATOS_IMAGEN, p. ej. "PNG" o "JPEG".

    Returns:
        Ruta del archivo convertido (misma carpeta, nuevo nombre).

    Raises:
        ValueError: Si el formato destino no está soportado.
        FileNotFoundError: Si el archivo de origen no existe.
    """
    if formato_destino not in FORMATOS_IMAGEN:
        raise ValueError(f"Formato no soportado: {formato_destino}")

    ruta_origen = Path(origen)
    if not ruta_origen.exists():
        raise FileNotFoundError(f"Archivo no encontrado: {origen}")

    extension = "jpg" if formato_destino == "JPEG" else formato_destino.lower()
    ruta_destino = ruta_origen.with_suffix(f".{extension}")

    with Image.open(ruta_origen) as img:
        # JPEG no soporta transparencia; convertir a RGB si es necesario.
        if formato_destino == "JPEG" and img.mode in ("RGBA", "P"):
            img = img.convert("RGB")
        img.save(ruta_destino, format=FORMATOS_IMAGEN[formato_destino])

    return ruta_destino
