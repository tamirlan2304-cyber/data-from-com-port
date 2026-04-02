# System imports
import os
import io
from typing import Optional
from pathlib import Path

# External imports

# User imports
from config import config
from utils import confirm_from_console
from byte_source.bytes_source import BytesSource, BytesSourceFactory
from byte_source.file_source.file_source_error import FileReadError

#########################

# Класс для использования бинарного файла в качестве источника данных
class FileSource(BytesSource):
    _bin_file: io.BufferedReader

    def __init__(self, file_name: str | Path):
        self._filename: str | Path = file_name

    def setup(self):
        self._bin_file = open(self._filename, 'rb')

    def cleanup(self):
        self._bin_file.close()

    def read_byte(self) -> bytes:
        try:
            data = self._bin_file.read(1)
            if not data:
                raise FileReadError("Достигнут конец файла")
            return data
        except OSError as err:
            raise FileReadError(f'Ошибка чтения файла: {err}', original_exception=err)


# Класс для настройки FileSource
class FileSourceSetting(BytesSourceFactory):
    def __init__(self):
        self._file_path: Optional[Path] = None

    def configure_source(self):
        cached_path = config.file_source.cached_path

        if cached_path and cached_path.is_file():
            print(f'Использовать файл "{cached_path}" в качестве источника данных?')
            if confirm_from_console():
                self._file_path = cached_path
                return
        self._load_filename_from_console()

    def __del__(self):
        config.save()

    def get_bytes_source(self) -> BytesSource:
        if not self._file_path:
            raise RuntimeError('Имя файла не задано!')
        return FileSource(self._file_path)

    def _load_filename_from_console(self):
        user_filename = input('Введите абсолютный путь log файла с записанными данными:\n')
        user_filename = Path(user_filename).resolve()
        print()

        if user_filename.is_file():
            self._file_path = user_filename
            config.file_source.filename = user_filename
            config.save()
        else:
            print(f'Не удаётся найти файл "{user_filename}"!\n'
                  f'Проверьте корректность ввода.\n')
            exit(1)