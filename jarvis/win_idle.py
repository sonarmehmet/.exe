# Decompiled with PyLingual (https://pylingual.io)
# Internal filename: 'jarvis\\win_idle.py'
# Bytecode version: 3.12.0rc2 (3531)
# Source timestamp: 1970-01-01 00:00:00 UTC (0)

"""Windows: klavye ve fare kaç saniyedir durgun (proactive.system_idle\'ın karşılığı; izin gerektirmez).\n\nKendiliğinden konuşma buna bakarak kullanıcının başında olup olmadığını anlar: su ve mola hatırlatmaları,\nsessizlik açılışları boş odaya söylenmez. Yalnızca Windows\'ta içe aktarılır.\n"""
from __future__ import annotations
import ctypes
from ctypes import wintypes
class _LastInput(ctypes.Structure):
    _fields_ = [('cbSize', wintypes.UINT), ('dwTime', wintypes.DWORD)]
_user32 = ctypes.WinDLL('user32')
_user32.GetLastInputInfo.argtypes = [ctypes.POINTER(_LastInput)]
_user32.GetLastInputInfo.restype = wintypes.BOOL
_kernel32 = ctypes.WinDLL('kernel32')
_kernel32.GetTickCount64.restype = ctypes.c_ulonglong
def seconds() -> float | None:
    """Son klavye/fare girdisinden bu yana geçen süre (sn); oturum geneli, bütün uygulamalara giden girdi sayılır."""
    info = _LastInput(ctypes.sizeof(_LastInput), 0)
    if not _user32.GetLastInputInfo(ctypes.byref(info)):
        return
    else:
        return ((_kernel32.GetTickCount64() & 4294967295) - info.dwTime & 4294967295) / 1000.0