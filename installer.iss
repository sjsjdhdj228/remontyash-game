#define MyAppName "Ремонтяш: Последний админ"
#ifndef MyAppVersion
  #define MyAppVersion "1.0.0"
#endif
[Setup]
AppId={{C16A1E19-2B8D-4E4B-A0C3-000000000001}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
DefaultDirName={autopf}\RemontyashGame
DefaultGroupName={#MyAppName}
OutputDir=installer_output
OutputBaseFilename=RemontyashSetup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64
[Files]
Source: "dist\RemontyashGame.exe"; DestDir: "{app}"; Flags: ignoreversion
[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\RemontyashGame.exe"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\RemontyashGame.exe"
[Run]
Filename: "{app}\RemontyashGame.exe"; Description: "Запустить игру"; Flags: postinstall nowait skipifsilent
