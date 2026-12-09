from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrderBy(str, Enum):
    """The sort order to apply to the results, based on the value specified by the attributeName property. Valid values
    are: ASC, sort the results in ascending order; and, DESC, sort the results in descending order."""

    ASC = "ASC"
    DESC = "DESC"

    __str__ = str.__str__


OrderByOrStr: TypeAlias = Annotated[OrderBy | str, open_enum_validator(OrderBy)]
