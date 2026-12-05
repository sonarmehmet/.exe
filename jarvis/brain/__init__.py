# Decompiled with PyLingual (https://pylingual.io)
# Internal filename: 'jarvis\\brain\\__init__.py'
# Bytecode version: 3.12.0rc2 (3531)
# Source timestamp: 1970-01-01 00:00:00 UTC (0)

"""Beyin sağlayıcıları. Bugün: Gemini Live. İleride: Claude."""
from .base import Brain, Listener
def create(provider: str, listener: Listener, persona) -> Brain:
    if provider == 'gemini':
        from .gemini_live import GeminiLiveBrain
        return GeminiLiveBrain(listener, persona)
    else:
        raise ValueError(f'Bilinmeyen beyin: {provider}')
__all__ = ['Brain', 'Listener', 'create']