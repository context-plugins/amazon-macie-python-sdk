from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.day_of_week import DayOfWeekOrStr


class WeeklySchedule(SdkBaseModel):
    day_of_week: Optional[DayOfWeekOrStr] = Field(default=UNSET, alias="dayOfWeek")
    """The day of the week when Amazon Macie runs the job."""


class WeeklyScheduleDict(TypedDict):
    day_of_week: NotRequired[DayOfWeekOrStr]
