; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{E0C2F284-1030-58A1-9B1C-C4964351BD26}
AppName=LED Brick Bounce
AppVersion={#AppVersion}
AppVerName=LED Brick Bounce {#AppVersion}
DefaultDirName={autopf}\LED Brick Bounce
DefaultGroupName=LED Brick Bounce
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDBrickBounceSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDBrickBounce.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDBrickBounce\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Brick Bounce"; Filename: "{app}\LEDBrickBounce.exe"
Name: "{autodesktop}\LED Brick Bounce"; Filename: "{app}\LEDBrickBounce.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDBrickBounce.exe"; Description: "&Play LED Brick Bounce now"; Flags: nowait postinstall skipifsilent
