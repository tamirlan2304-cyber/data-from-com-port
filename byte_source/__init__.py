"""
Пакет для реализации источников данных
"""

__version__ = '1.0.0'
__author__ = 'Tamirlan Galeev'

# --------------------------------------------------------

from .bytes_source import BytesSource, BytesSourceFactory
from .com_port import ComPortSetting
from .file_source import FileSourceSetting

# --------------------------------------------------------

__all__ = [
    'BytesSource',
    'BytesSourceFactory',
    'ComPortSetting',
    'FileSourceSetting',
]

# --------------------------------------------------------
