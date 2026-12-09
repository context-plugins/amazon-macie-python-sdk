from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Description(str, Enum):
    """The qualitative representation of the finding's severity, ranging from Low (least severe) to High (most
    severe)."""

    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

    __str__ = str.__str__


DescriptionOrStr: TypeAlias = Annotated[Description | str, open_enum_validator(Description)]
