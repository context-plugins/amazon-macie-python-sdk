from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparatorListJobsFilterTerm(str, Enum):
    """The operator to use to filter the results."""

    EQ = "EQ"
    GT = "GT"
    GTE = "GTE"
    LT = "LT"
    LTE = "LTE"
    NE = "NE"
    CONTAINS = "CONTAINS"
    STARTS_WITH = "STARTS_WITH"

    __str__ = str.__str__


ComparatorListJobsFilterTermOrStr: TypeAlias = Annotated[
    ComparatorListJobsFilterTerm | str, open_enum_validator(ComparatorListJobsFilterTerm)
]
