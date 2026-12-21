; trayshift.iss
; Script de Inno Setup para generar Trayshift_Setup.exe

#define AppName "Trayshift"
#define AppVersion "1.0.0"
#define AppPublisher "alexcampsj-ops"
#define AppURL "https://github.com/alexcampsj-ops/Trayshift"
#define AppExeName "Trayshift.exe"

[Setup]
AppId={{B7F3A2D1-4E8C-4F2A-9B6D-1C3E5A7F9B2D}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher={#AppPublisher}
AppPublisherURL={#AppURL}
AppSupportURL={#AppURL}
AppUpdatesURL={#AppURL}
DefaultDirName={autopf}\{#AppName}
DefaultGroupName={#AppName}
DisableProgramGroupPage=yes
OutputDir=installer
OutputBaseFilename=Trayshift_Setup
SetupIconFile=assets\icon.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern
; Requiere privilegios de administrador para instalar en Program Files.
PrivilegesRequired=admin

[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"

[Tasks]
; Opción para arrancar la app al iniciar Windows.
Name: "startup"; Description: "Iniciar Trayshift al arrancar Windows"; GroupDescription: "Opciones adicionales:"; Flags: unchecked

[Files]
; El ejecutable principal generado por PyInstaller.
Source: "dist\{#AppExeName}"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
; Acceso directo en el menú de inicio.
Name: "{group}\{#AppName}"; Filename: "{app}\{#AppExeName}"
; Acceso directo para desinstalar.
Name: "{group}\Desinstalar {#AppName}"; Filename: "{uninstallexe}"

[Registry]
; Arrancar con Windows si el usuario marcó la opción.
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: string; ValueName: "{#AppName}"; ValueData: """{app}\{#AppExeName}"""; Flags: uninsdeletevalue; Tasks: startup

[Run]
; Lanzar la app al terminar la instalación.
Filename: "{app}\{#AppExeName}"; Description: "Iniciar {#AppName}"; Flags: nowait postinstall skipifsilent
