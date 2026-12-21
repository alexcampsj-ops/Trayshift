"""
Trayshift
Conversor de archivos desde la bandeja del sistema.
"""

from app.tray import iniciar_bandeja
from app.updater import verificar_actualizacion

if __name__ == "__main__":
    verificar_actualizacion()
    iniciar_bandeja()
