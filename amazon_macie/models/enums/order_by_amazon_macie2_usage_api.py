from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrderByAmazonMacie2UsageApi(str, Enum):
    """The sort order to apply to the results, based on the value for the field specified by the key property. Valid
    values are: ASC, sort the results in ascending order; and, DESC, sort the results in descending order."""

    ASC = "ASC"
    DESC = "DESC"

    __str__ = str.__str__


OrderByAmazonMacie2UsageApiOrStr: TypeAlias = Annotated[
    OrderByAmazonMacie2UsageApi | str, open_enum_validator(OrderByAmazonMacie2UsageApi)
]
