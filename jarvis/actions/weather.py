# Decompiled with PyLingual (https://pylingual.io)
# Internal filename: 'jarvis\\actions\\weather.py'
# Bytecode version: 3.12.0rc2 (3531)
# Source timestamp: 1970-01-01 00:00:00 UTC (0)

"""Hava durumu özeti (wttr.in): şimdi, bugünün kalanı ve önümüzdeki iki gün.\n\nKonum verilmezse Ayarlar › KONUM\'daki yer (bulunduysa koordinatıyla), o da boşsa IP adresinden bulunan konum\nkullanılır. Veriyi okuma işi `jarvis.wx`\'te; ekrandaki panel de aynı veriyi kullanır.\n"""
from __future__ import annotations
from .. import geo, settings, wx
def get_weather_summary(location: str | None=None) -> str:
    asked = (location or '').strip()
    spot = None if asked else geo.chosen()
    target = asked or str(settings.get('location') or '').strip()
    try:
        if spot:
            return wx.summary(wx.fetch(geo.coords(spot)), spot['label'])
        else:
            return wx.summary(wx.fetch(target), target)
    except Exception:
        return 'Hava durumu bilgisi şu anda alınamadı.'