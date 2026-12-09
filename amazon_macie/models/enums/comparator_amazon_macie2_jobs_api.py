from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparatorAmazonMacie2JobsApi(str, Enum):
    """The operator to use in the condition. Valid values are EQ (equals) and NE (not equals)."""

    EQ = "EQ"
    GT = "GT"
    GTE = "GTE"
    LT = "LT"
    LTE = "LTE"
    NE = "NE"
    CONTAINS = "CONTAINS"
    STARTS_WITH = "STARTS_WITH"

    __str__ = str.__str__


ComparatorAmazonMacie2JobsApiOrStr: TypeAlias = Annotated[
    ComparatorAmazonMacie2JobsApi | str, open_enum_validator(ComparatorAmazonMacie2JobsApi)
]
