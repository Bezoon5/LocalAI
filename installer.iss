[Setup]
AppId={{B39257BC-0F7D-4E61-98AF-93B27C6C06A2}
AppName=LocalAI Workbench
AppVersion=8.0.0-rebuild
DefaultDirName={localappdata}\Programs\LocalAI Workbench
DefaultGroupName=LocalAI Workbench
OutputDir=installer_output
OutputBaseFilename=LocalAIWorkbench_Setup
Compression=lzma
SolidCompression=yes
PrivilegesRequired=lowest
WizardStyle=modern
[Files]
Source: "dist\LocalAIWorkbench.exe"; DestDir: "{app}"; Flags: ignoreversion
[Tasks]
Name: "desktopicon"; Description: "Create desktop shortcut"
[Icons]
Name: "{group}\LocalAI Workbench"; Filename: "{app}\LocalAIWorkbench.exe"
Name: "{autodesktop}\LocalAI Workbench"; Filename: "{app}\LocalAIWorkbench.exe"; Tasks: desktopicon
[Run]
Filename: "{app}\LocalAIWorkbench.exe"; Flags: nowait postinstall skipifsilent
