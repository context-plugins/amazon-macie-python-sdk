from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeRange(str, Enum):
    """The inclusive time period that the usage data applies to. Possible values are: MONTH_TO_DATE, for the current
    calendar month to date; and, PAST_30_DAYS, for the preceding 30 days."""

    MONTH_TO_DATE = "MONTH_TO_DATE"
    PAST_30_DAYS = "PAST_30_DAYS"

    __str__ = str.__str__


TimeRangeOrStr: TypeAlias = Annotated[TimeRange | str, open_enum_validator(TimeRange)]
