:: run with .\\package.bat
echo off

:: Set the name of the app folder to package (under dist/)
set appfolder=dist/ATPT

:: Sign the application EXE file (add any other files to sign here).
:: signtool sign /f "cert.pfx" /p password /d "Arla" /t http://time.certum.pl /v dist/app/app.exe

:: Generate a build-unique (version-specific) identifier, write & read from file.
python guid.py > versionuuid
set /p versionuuid= < versionuuid

:: Get version, write & read from file.
python version.py > version
set /p version= < version

echo *********************************************************************
echo Version: %version%; Version UUID: %versionuuid%
echo *********************************************************************

:: Collect the files from the PyInstaller build folder, generating files.wxs.
echo Collecting files.
heat dir %appfolder% -cg DataFiles -dr DYNAMIC -gg -sreg -srd -platform x64 -out packaging/files.wxs

:: Generate the msi installer.
echo Compiling.
candle packaging/package.wxs packaging/files.wxs packaging/ui/STWixUI_InstallDir.wxs packaging/ui/STShortcutDlg.wxs -dVersionUUID=%versionuuid% -dVersion=%version%

echo Linking.
light package.wixobj files.wixobj STWixUI_InstallDir.wixobj STShortcutDlg.wixobj -b %appfolder%  -o "Arla Tank Planning Tool %version% Installer.msi" -ext WixUIExtension

:: Sign the msi installer.
:: signtool sign /f "cert.pfx" /p password /d "Arla Tank Planning Tool Installer" /t http://time.certum.pl /v "Arla Tank Planning Tool %version% Installer.msi"