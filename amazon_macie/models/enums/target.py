from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Target(str, Enum):
    """The type of object to apply the condition to."""

    S3_OBJECT = "S3_OBJECT"

    __str__ = str.__str__


TargetOrStr: TypeAlias = Annotated[Target | str, open_enum_validator(Target)]
