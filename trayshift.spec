# trayshift.spec
# Configuración de PyInstaller para generar Trayshift.exe

from PyInstaller.utils.hooks import collect_data_files

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        # Incluir el icono de la bandeja en el ejecutable.
        ('assets/icon.png', 'assets'),
    ],
    hiddenimports=[
        # pystray requiere el backend de Windows explícitamente.
        'pystray._win32',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='Trayshift',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    # Sin ventana de consola.
    console=False,
    # Icono del .exe en el Explorador de Windows.
    icon='assets/icon.png',
    # Un solo archivo ejecutable.
    onefile=True,
)
