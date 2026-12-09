from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobTypeJobSummary(str, Enum):
    """The schedule for running the job. Possible values are: ONE_TIME - The job runs only once. SCHEDULED - The job
    runs on a daily, weekly, or monthly basis."""

    ONE_TIME = "ONE_TIME"
    SCHEDULED = "SCHEDULED"

    __str__ = str.__str__


JobTypeJobSummaryOrStr: TypeAlias = Annotated[JobTypeJobSummary | str, open_enum_validator(JobTypeJobSummary)]
