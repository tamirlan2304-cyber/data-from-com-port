# System imports
from typing import Optional

# External imports
from pydantic import BaseModel, Field, field_validator

# User imports

#############################################

DEFAULT_BAUDRATES = [9600, 57600, 115200, 230400, 460800, 921600]

class ComPortConfig(BaseModel):
    """Настройки COM-порта"""

    name: Optional[str] = None
    desc: Optional[str] = None
    hwid: Optional[str] = None
    baudrate_list: list[int] = Field(default_factory=lambda: DEFAULT_BAUDRATES.copy())
    baudrate: Optional[int] = Field(
        None,
        description="Скорость передачи данных (допустимые значения: 9600, 57600, 115200, 230400, 460800, 921600)"
    )

    @field_validator('baudrate')
    @classmethod
    def _validate_baudrate(cls, v: Optional[int]) -> Optional[int]:
        if v is None:
            return v
        if v not in DEFAULT_BAUDRATES:
            raise ValueError(f'baudrate должен быть одним из {DEFAULT_BAUDRATES}')
        return v