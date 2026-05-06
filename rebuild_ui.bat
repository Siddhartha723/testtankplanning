:: Use .\\rebuild_ui.bat to run it in Pycharm terminal

@echo off
set uifiles="%cd%\tool\graphics\ui_files\*.ui"
for %%f in (%uifiles%) do (
echo Building .ui from %%f to %%~df%%~pf%%~nf.py
pyuic5 "%%f" -o "%%~pf%%~nf.py"
)
@echo on 