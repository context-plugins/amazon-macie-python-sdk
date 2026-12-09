from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeRangeUsageStatisticsRequest(str, Enum):
    """The inclusive time period to query usage data for. Valid values are: MONTH_TO_DATE, for the current calendar
    month to date; and, PAST_30_DAYS, for the preceding 30 days. If you don't specify a value, Amazon Macie provides
    usage data for the preceding 30 days."""

    MONTH_TO_DATE = "MONTH_TO_DATE"
    PAST_30_DAYS = "PAST_30_DAYS"

    __str__ = str.__str__


TimeRangeUsageStatisticsRequestOrStr: TypeAlias = Annotated[
    TimeRangeUsageStatisticsRequest | str, open_enum_validator(TimeRangeUsageStatisticsRequest)
]
