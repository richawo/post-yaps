from enum import StrEnum

class PlatformSettingType(StrEnum):
    BOOLEAN = "boolean"
    ENUM = "enum"
    NUMBER = "number"
    STRING = "string[]"
    STRING_MAP = "string-map"

    def __str__(self) -> str:
        return str(self.value)
