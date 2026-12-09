from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobTypeJobsRequest(str, Enum):
    """The schedule for running the job. Valid values are: ONE_TIME - Run the job only once. If you specify this value,
    don't specify a value for the scheduleFrequency property. SCHEDULED - Run the job on a daily, weekly, or monthly
    basis. If you specify this value, use the scheduleFrequency property to specify the recurrence pattern for the
    job."""

    ONE_TIME = "ONE_TIME"
    SCHEDULED = "SCHEDULED"

    __str__ = str.__str__


JobTypeJobsRequestOrStr: TypeAlias = Annotated[JobTypeJobsRequest | str, open_enum_validator(JobTypeJobsRequest)]
