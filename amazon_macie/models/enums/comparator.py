from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Comparator(str, Enum):
    """The operator to use in the condition. Valid values are EQ (equals) and NE (not equals)."""

    EQ = "EQ"
    NE = "NE"

    __str__ = str.__str__


ComparatorOrStr: TypeAlias = Annotated[Comparator | str, open_enum_validator(Comparator)]
