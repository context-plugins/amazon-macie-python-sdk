from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparatorTagScopeTerm(str, Enum):
    """The operator to use in the condition. Valid values are EQ (equals) or NE (not equals)."""

    EQ = "EQ"
    GT = "GT"
    GTE = "GTE"
    LT = "LT"
    LTE = "LTE"
    NE = "NE"
    CONTAINS = "CONTAINS"
    STARTS_WITH = "STARTS_WITH"

    __str__ = str.__str__


ComparatorTagScopeTermOrStr: TypeAlias = Annotated[
    ComparatorTagScopeTerm | str, open_enum_validator(ComparatorTagScopeTerm)
]
