from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparatorAmazonMacie2UsageApi(str, Enum):
    """The operator to use in the condition. If the value for the key property is accountId, this value must be
    CONTAINS. If the value for the key property is any other supported field, this value can be EQ, GT, GTE, LT, LTE, or
    NE."""

    GT = "GT"
    GTE = "GTE"
    LT = "LT"
    LTE = "LTE"
    EQ = "EQ"
    NE = "NE"
    CONTAINS = "CONTAINS"

    __str__ = str.__str__


ComparatorAmazonMacie2UsageApiOrStr: TypeAlias = Annotated[
    ComparatorAmazonMacie2UsageApi | str, open_enum_validator(ComparatorAmazonMacie2UsageApi)
]
