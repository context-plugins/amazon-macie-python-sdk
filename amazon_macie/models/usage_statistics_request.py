from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.time_range_usage_statistics_request import TimeRangeUsageStatisticsRequestOrStr
from .usage_statistics_filter import UsageStatisticsFilter, UsageStatisticsFilterDict
from .usage_statistics_sort_by import UsageStatisticsSortBy, UsageStatisticsSortByDict


class UsageStatisticsRequest(SdkBaseModel):
    filter_by: Optional[list[UsageStatisticsFilter]] = Field(default=UNSET, alias="filterBy")
    """An array of objects, one for each condition to use to filter the query results. If you specify more than one
    condition, Amazon Macie uses an AND operator to join the conditions."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to include in each page of the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken string that specifies which page of results to return in a paginated response."""

    sort_by: Optional[UsageStatisticsSortBy] = Field(default=UNSET, alias="sortBy")
    time_range: Optional[TimeRangeUsageStatisticsRequestOrStr] = Field(default=UNSET, alias="timeRange")
    """The inclusive time period to query usage data for. Valid values are: MONTH_TO_DATE, for the current calendar
    month to date; and, PAST_30_DAYS, for the preceding 30 days. If you don't specify a value, Amazon Macie provides
    usage data for the preceding 30 days."""


class UsageStatisticsRequestDict(TypedDict):
    filter_by: NotRequired[list[UsageStatisticsFilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    sort_by: NotRequired[UsageStatisticsSortByDict]
    time_range: NotRequired[TimeRangeUsageStatisticsRequestOrStr]
