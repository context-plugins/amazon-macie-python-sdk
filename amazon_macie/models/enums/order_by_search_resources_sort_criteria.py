from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OrderBySearchResourcesSortCriteria(str, Enum):
    """The sort order to apply to the results, based on the value for the property specified by the attributeName
    property. Valid values are: ASC, sort the results in ascending order; and, DESC, sort the results in descending
    order."""

    ASC = "ASC"
    DESC = "DESC"

    __str__ = str.__str__


OrderBySearchResourcesSortCriteriaOrStr: TypeAlias = Annotated[
    OrderBySearchResourcesSortCriteria | str, open_enum_validator(OrderBySearchResourcesSortCriteria)
]
