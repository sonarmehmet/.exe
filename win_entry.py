# Decompiled with PyLingual (https://pylingual.io)
# Internal filename: 'win_entry.py'
# Bytecode version: 3.12.0rc2 (3531)
# Source timestamp: 1970-01-01 00:00:00 UTC (0)

"""JARVIS.exe\'nin giriş noktası (PyInstaller bunu çalıştırır; bkz. scripts/build_win.py).\n\n`python -m jarvis` ile aynı yol: jarvis/__main__.py (tek örnek kilidi, konsolsuz günlük, hata kutusu).\n"""
import runpy
runpy.run_module('jarvis', run_name='__main__', alter_sys=True)