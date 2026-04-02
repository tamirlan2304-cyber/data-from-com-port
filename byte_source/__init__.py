"""
Пакет для реализации источников данных
"""

__version__ = '1.0.0'
__author__ = 'Tamirlan Galeev'

# --------------------------------------------------------

from byte_source.bytes_source import BytesSource, BytesSourceFactory
from byte_source.read_error import ReadError

# --------------------------------------------------------

__all__ = [
    'BytesSource',
    'BytesSourceFactory',
    'ReadError'
]

# --------------------------------------------------------
