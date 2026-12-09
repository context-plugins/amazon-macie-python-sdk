from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparatorSimpleScopeTerm(str, Enum):
    """The operator to use in the condition. Valid values for each supported property (key) are: OBJECT_EXTENSION - EQ
    (equals) or NE (not equals) OBJECT_KEY - STARTS_WITH OBJECT_LAST_MODIFIED_DATE - EQ (equals), GT (greater than), GTE
    (greater than or equals), LT (less than), LTE (less than or equals), or NE (not equals) OBJECT_SIZE - EQ (equals),
    GT (greater than), GTE (greater than or equals), LT (less than), LTE (less than or equals), or NE (not equals)"""

    EQ = "EQ"
    GT = "GT"
    GTE = "GTE"
    LT = "LT"
    LTE = "LTE"
    NE = "NE"
    CONTAINS = "CONTAINS"
    STARTS_WITH = "STARTS_WITH"

    __str__ = str.__str__


ComparatorSimpleScopeTermOrStr: TypeAlias = Annotated[
    ComparatorSimpleScopeTerm | str, open_enum_validator(ComparatorSimpleScopeTerm)
]
