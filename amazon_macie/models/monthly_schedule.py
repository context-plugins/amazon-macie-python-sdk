from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MonthlySchedule(SdkBaseModel):
    day_of_month: Optional[int] = Field(default=UNSET, alias="dayOfMonth")
    """The numeric day of the month when Amazon Macie runs the job. This value can be an integer from 1 through 31. If
    this value exceeds the number of days in a certain month, Macie doesn't run the job that month. Macie runs the job
    only during months that have the specified day. For example, if this value is 31 and a month has only 30 days, Macie
    doesn't run the job that month. To run the job every month, specify a value that's less than 29."""


class MonthlyScheduleDict(TypedDict):
    day_of_month: NotRequired[int]
