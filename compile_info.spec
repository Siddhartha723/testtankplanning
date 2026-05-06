# -*- mode: python ; coding: utf-8 -*-


block_cipher = None


a = Analysis(['main.py'],
             pathex=['C:\\Users\\cach\\Implement\\AFI Tank Planning - feasibility (PI01835) (CS) (31293) - Documents\\40 Working documents\\CACH\\Arla Tank Planning Tool - Python'],
             binaries=[],
             datas=[('config.yaml', '.' ),
                    ('log_config.yaml', '.' ),
                    ('tool/graphics/images/', 'tool/graphics/images/' ),
                    ('tool/graphics/icons/', 'tool/graphics/icons/' ),
                    ('Backup_Plan_Template.xlsm', '.' ),
                    ('Volumes_Template.xlsx', '.' )
                    ],
             hiddenimports=['win32api'],
             hookspath=[],
             hooksconfig={},
             runtime_hooks=[],
             excludes=['pytest','wx','cairo','tkinter','PyQt6','PySide2','PySide6','PIL','pillow','matplotlib','scipy'],
             win_no_prefer_redirects=False,
             win_private_assemblies=False,
             cipher=block_cipher,
             noarchive=False)
pyz = PYZ(a.pure, a.zipped_data,
             cipher=block_cipher)

exe = EXE(pyz,
          a.scripts,
          [],
          exclude_binaries=True,
          name='main',
          debug=False,
          bootloader_ignore_signals=False,
          strip=False,
          upx=True,
          console=False,
          disable_windowed_traceback=False,
          target_arch=None,
          codesign_identity=None,
          entitlements_file=None )
coll = COLLECT(exe,
               a.binaries,
               a.zipfiles,
               a.datas,
               strip=False,
               upx=True,
               upx_exclude=[],
               name='ATPT')
