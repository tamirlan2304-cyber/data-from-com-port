# -*- coding: utf-8 -*-
""" Пакет управления конфигурацией приложения """

version = '1.0.0'
author = 'Tamirlan Galeev'

# --------------------------------------------------------

from pathlib import Path
from config.app_config import AppConfig

# Определяем путь к файлу конфигурации
_config_path = Path(__file__).parent / "settings.json"

# Глобальный экземпляр конфигурации
config = AppConfig.load(_config_path)

# --------------------------------------------------------

all = [
    'config',
    'AppConfig',
]

# --------------------------------------------------------