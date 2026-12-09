from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeySimpleScopeTerm(str, Enum):
    """The object property to use in the condition."""

    OBJECT_EXTENSION = "OBJECT_EXTENSION"
    OBJECT_LAST_MODIFIED_DATE = "OBJECT_LAST_MODIFIED_DATE"
    OBJECT_SIZE = "OBJECT_SIZE"
    OBJECT_KEY = "OBJECT_KEY"

    __str__ = str.__str__


KeySimpleScopeTermOrStr: TypeAlias = Annotated[KeySimpleScopeTerm | str, open_enum_validator(KeySimpleScopeTerm)]
