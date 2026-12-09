from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeNameAmazonMacie2FindingsApi(str, Enum):
    """The grouping to sort the results by. Valid values are: count, sort the results by the number of findings in each
    group of results; and, groupKey, sort the results by the name of each group of results."""

    GROUP_KEY = "groupKey"
    COUNT = "count"

    __str__ = str.__str__


AttributeNameAmazonMacie2FindingsApiOrStr: TypeAlias = Annotated[
    AttributeNameAmazonMacie2FindingsApi | str, open_enum_validator(AttributeNameAmazonMacie2FindingsApi)
]
