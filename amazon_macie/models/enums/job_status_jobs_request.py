from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusJobsRequest(str, Enum):
    """The new status for the job. Valid values are: CANCELLED - Stops the job permanently and cancels it. This value is
    valid only if the job's current status is IDLE, PAUSED, RUNNING, or USER_PAUSED. If you specify this value and the
    job's current status is RUNNING, Amazon Macie immediately begins to stop all processing tasks for the job. You can't
    resume or restart a job after you cancel it. RUNNING - Resumes the job. This value is valid only if the job's
    current status is USER_PAUSED. If you paused the job while it was actively running and you specify this value less
    than 30 days after you paused"""

    RUNNING = "RUNNING"
    PAUSED = "PAUSED"
    CANCELLED = "CANCELLED"
    COMPLETE = "COMPLETE"
    IDLE = "IDLE"
    USER_PAUSED = "USER_PAUSED"

    __str__ = str.__str__


JobStatusJobsRequestOrStr: TypeAlias = Annotated[JobStatusJobsRequest | str, open_enum_validator(JobStatusJobsRequest)]
