from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.time_range import TimeRangeOrStr
from .usage_record import UsageRecord, UsageRecordDict


class GetUsageStatisticsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""

    records: Optional[list[UsageRecord]] = UNSET
    """An array of objects that contains the results of the query. Each object contains the data for an account that
    matches the filter criteria specified in the request."""

    time_range: Optional[TimeRangeOrStr] = Field(default=UNSET, alias="timeRange")
    """The inclusive time period that the usage data applies to. Possible values are: MONTH_TO_DATE, for the current
    calendar month to date; and, PAST_30_DAYS, for the preceding 30 days."""


class GetUsageStatisticsResponseDict(TypedDict):
    next_token: NotRequired[str]
    records: NotRequired[list[UsageRecordDict]]
    time_range: NotRequired[TimeRangeOrStr]
