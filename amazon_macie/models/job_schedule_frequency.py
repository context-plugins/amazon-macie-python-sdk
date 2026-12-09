from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .monthly_schedule import MonthlySchedule, MonthlyScheduleDict
from .weekly_schedule import WeeklySchedule, WeeklyScheduleDict


class JobScheduleFrequency(SdkBaseModel):
    daily_schedule: Optional[dict[str, Any]] = Field(default=UNSET, alias="dailySchedule")
    monthly_schedule: Optional[MonthlySchedule] = Field(default=UNSET, alias="monthlySchedule")
    weekly_schedule: Optional[WeeklySchedule] = Field(default=UNSET, alias="weeklySchedule")


class JobScheduleFrequencyDict(TypedDict):
    daily_schedule: NotRequired[dict[str, Any]]
    monthly_schedule: NotRequired[MonthlyScheduleDict]
    weekly_schedule: NotRequired[WeeklyScheduleDict]
