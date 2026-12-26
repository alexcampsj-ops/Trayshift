# Trayshift

Convert files straight from your system tray. No apps to open, no uploads, no websites. Everything happens locally on your computer.

<!-- TODO: add a short GIF of the app in use (right click → Image → JPEG → pick file → done) -->
<!-- ![Trayshift demo](assets/demo.gif) -->

## Features

- **Lives in the system tray**: right click the icon, choose a format, pick a file, done.
- **Image conversion**: PNG ↔ JPEG (more formats coming, see the [roadmap](ROADMAP.md)).
- **Private**: your files never leave your computer.
- **Updates**: checks GitHub for new versions and asks before installing. You can also check manually from the tray menu.
- **Bilingual**: English and Spanish, selected automatically from your system language (English by default).

## Download

Get the latest installer from the [Releases page](https://github.com/alexcampsj-ops/Trayshift/releases/latest) and run `Trayshift_Setup.exe`.

Requires Windows. Linux support is planned (see the [roadmap](ROADMAP.md)).

> **Note about Windows SmartScreen:** the installer is not code-signed yet, so Windows may show a "Windows protected your PC" warning the first time. Click **More info → Run anyway** to continue. Some antivirus programs can also flag executables built with PyInstaller as false positives. The full source code is in this repository, and you can build it yourself (see below).

## Usage

1. Right click the Trayshift icon in the system tray.
2. Open **Image** and choose the format you want to convert **to** (PNG or JPEG).
3. Select the image in the file dialog.
4. The converted file is saved in the same folder as the original.

Converting a PNG with transparency to JPEG fills the transparent areas, since JPEG does not support transparency.

## Building from source

Requires Python 3.10 or newer.

```
git clone https://github.com/alexcampsj-ops/Trayshift.git
cd Trayshift
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

To build the executable:

```
pyinstaller trayshift.spec
```

The result is `dist/Trayshift.exe`. To build the installer, open `trayshift.iss` with [Inno Setup](https://jrsoftware.org/isinfo.php) and compile it. The output is `installer/Trayshift_Setup.exe`.

## Project structure

```
Trayshift/
├── app/
│   ├── converter.py   # Conversion logic (Pillow)
│   ├── gui.py         # Dialogs (tkinter)
│   ├── i18n.py        # English / Spanish texts
│   ├── tray.py        # Tray icon and menu (pystray)
│   ├── updater.py     # Update check via GitHub Releases
│   └── version.py     # Current version
├── assets/            # Icons
├── main.py            # Entry point
├── trayshift.spec     # PyInstaller config
└── trayshift.iss      # Inno Setup installer script
```

## Roadmap

See [ROADMAP.md](ROADMAP.md). Have a feature request? Open an issue.

## License

See [LICENSE](LICENSE).
