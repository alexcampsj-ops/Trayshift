"""
i18n.py
Internacionalización de la aplicación.
Detecta el idioma del sistema y carga los textos correspondientes.
Por defecto usa inglés si el idioma del sistema no es español.
"""

import locale

TEXTOS = {
    "es": {
        # Menú de la bandeja
        "menu_imagen":      "Imagen",
        "menu_actualizar":  "Buscar actualizaciones",
        "menu_salir":       "Salir",

        # Diálogo de selección de archivo
        "dialogo_titulo":   "Selecciona la imagen a convertir",
        "filtro_imagenes":  "Imágenes",
        "filtro_todos":     "Todos",

        # Notificaciones de conversión
        "exito_titulo":     "Conversión completada",
        "exito_mensaje":    "Archivo guardado en:\n{ruta}",
        "error_titulo":     "Error en la conversión",

        # Actualización
        "update_titulo":        "Actualización disponible",
        "update_mensaje":       "Hay una nueva versión disponible: v{version}\n\n¿Deseas actualizar ahora? La app se reiniciará automáticamente.",
        "sin_novedades_titulo": "Sin novedades",
        "sin_novedades_msg":    "Ya tienes la última versión instalada (v{version}).",
    },
    "en": {
        # Menú de la bandeja
        "menu_imagen":      "Image",
        "menu_actualizar":  "Check for updates",
        "menu_salir":       "Exit",

        # Diálogo de selección de archivo
        "dialogo_titulo":   "Select the image to convert",
        "filtro_imagenes":  "Images",
        "filtro_todos":     "All files",

        # Notificaciones de conversión
        "exito_titulo":     "Conversion completed",
        "exito_mensaje":    "File saved at:\n{ruta}",
        "error_titulo":     "Conversion error",

        # Actualización
        "update_titulo":        "Update available",
        "update_mensaje":       "A new version is available: v{version}\n\nDo you want to update now? The app will restart automatically.",
        "sin_novedades_titulo": "No updates",
        "sin_novedades_msg":    "You already have the latest version installed (v{version}).",
    },
}


def _detectar_idioma() -> str:
    """
    Detecta el idioma del sistema operativo.
    Devuelve 'es' si el sistema está en español, 'en' en cualquier otro caso.
    """
    try:
        idioma, _ = locale.getlocale()
        if idioma and idioma.lower().startswith("es"):
            return "es"
    except Exception:
        pass
    return "en"


# Idioma activo — se determina una sola vez al importar el módulo.
_idioma_activo = _detectar_idioma()


def t(clave: str, **kwargs) -> str:
    """
    Devuelve el texto traducido para la clave dada.
    Acepta variables opcionales para interpolar, p. ej. t('exito_mensaje', ruta='/ruta/archivo.jpg')
    """
    texto = TEXTOS[_idioma_activo].get(clave, TEXTOS["en"].get(clave, clave))
    return texto.format(**kwargs) if kwargs else texto
