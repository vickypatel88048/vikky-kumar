; Inno Setup script for Vicky AI Desktop Assistant
[Setup]
AppId={{8F4D9F8B-7E26-4E62-9A21-0D61C3C12B71}
AppName=Vicky AI Desktop Assistant
AppVersion=0.1.0
AppPublisher=Vicky AI
DefaultDirName={autopf}\Vicky AI Desktop Assistant
DefaultGroupName=Vicky AI Desktop Assistant
OutputDir=dist
OutputBaseFilename=Vicky-AI-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64
UninstallDisplayIcon={app}\Vicky AI.exe

[Files]
Source: "dist\Vicky AI\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Vicky AI Desktop Assistant"; Filename: "{app}\Vicky AI.exe"
Name: "{autodesktop}\Vicky AI Desktop Assistant"; Filename: "{app}\Vicky AI.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional icons:"; Flags: unchecked

[Run]
Filename: "{app}\Vicky AI.exe"; Description: "Launch Vicky AI Desktop Assistant"; Flags: postinstall nowait skipifsilent
