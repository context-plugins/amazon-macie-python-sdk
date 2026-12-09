from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.time_range import TimeRangeOrStr
from .usage_total import UsageTotal, UsageTotalDict


class GetUsageTotalsResponse(SdkBaseModel):
    time_range: Optional[TimeRangeOrStr] = Field(default=UNSET, alias="timeRange")
    """The inclusive time period that the usage data applies to. Possible values are: MONTH_TO_DATE, for the current
    calendar month to date; and, PAST_30_DAYS, for the preceding 30 days."""

    usage_totals: Optional[list[UsageTotal]] = Field(default=UNSET, alias="usageTotals")
    """An array of objects that contains the results of the query. Each object contains the data for a specific usage
    metric."""


class GetUsageTotalsResponseDict(TypedDict):
    time_range: NotRequired[TimeRangeOrStr]
    usage_totals: NotRequired[list[UsageTotalDict]]
