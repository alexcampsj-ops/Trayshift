"""
updater.py
Comprueba si hay una nueva versión en GitHub Releases y,
si la hay, la descarga en segundo plano y la instala en silencio.
"""

import os
import subprocess
import sys
import tempfile
import threading
import urllib.request
import json
from pathlib import Path
from packaging.version import Version

from app.version import __version__

# Repositorio de GitHub donde se publican las releases.
# Cambiar por el usuario/repositorio real antes de publicar.
GITHUB_REPO = "alexcampsj-ops/Trayshift"
API_URL = f"https://api.github.com/repos/{GITHUB_REPO}/releases/latest"


def _obtener_ultima_version() -> tuple[str, str] | None:
    """
    Consulta la API de GitHub y devuelve (version, url_instalador).
    Devuelve None si no hay conexión o no se encuentra el instalador.
    """
    try:
        req = urllib.request.Request(
            API_URL,
            headers={"User-Agent": "Trayshift-Updater"},
        )
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode())

        version_remota = data.get("tag_name", "").lstrip("v")

        # Buscar el asset que sea el instalador (.exe)
        url_instalador = None
        for asset in data.get("assets", []):
            if asset["name"].endswith(".exe"):
                url_instalador = asset["browser_download_url"]
                break

        if not version_remota or not url_instalador:
            return None

        return version_remota, url_instalador

    except Exception:
        # Sin conexión, timeout o respuesta inesperada → no hacer nada.
        return None


def _descargar_e_instalar(url: str) -> None:
    """
    Descarga el instalador en una carpeta temporal y lo ejecuta en modo silencioso.
    La app se cierra sola después de lanzar el instalador.
    """
    try:
        # Descargar el instalador en un archivo temporal.
        tmp_dir = Path(tempfile.mkdtemp())
        instalador = tmp_dir / "Trayshift_Setup.exe"

        urllib.request.urlretrieve(url, instalador)

        # Ejecutar el instalador en modo silencioso.
        # /SILENT: instala sin mostrar ventanas.
        # /CLOSEAPPLICATIONS: cierra la app actual si es necesario.
        # /RESTARTAPPLICATIONS: reinicia la app al terminar.
        subprocess.Popen(
            [str(instalador), "/SILENT", "/CLOSEAPPLICATIONS", "/RESTARTAPPLICATIONS"],
            creationflags=subprocess.DETACHED_PROCESS,
        )

        # Cerrar la instancia actual para que el instalador pueda reemplazar el .exe.
        os._exit(0)

    except Exception:
        # Si algo falla, la app sigue funcionando normalmente.
        pass


def verificar_actualizacion() -> None:
    """
    Punto de entrada público. Lanza la comprobación en un hilo separado
    para no bloquear el arranque de la app.
    """
    def _tarea():
        resultado = _obtener_ultima_version()
        if resultado is None:
            return

        version_remota, url_instalador = resultado

        if Version(version_remota) > Version(__version__):
            _descargar_e_instalar(url_instalador)

    threading.Thread(target=_tarea, daemon=True).start()
