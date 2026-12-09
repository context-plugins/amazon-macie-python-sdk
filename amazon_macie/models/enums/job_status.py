from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatus(str, Enum):
    """The current status of the job. Possible values are: CANCELLED - You cancelled the job or, if it's a one-time job,
    you paused the job and didn't resume it within 30 days. COMPLETE - For a one-time job, Amazon Macie finished
    processing the data specified for the job. This value doesn't apply to recurring jobs. IDLE - For a recurring job,
    the previous scheduled run is complete and the next scheduled run is pending. This value doesn't apply to one-time
    jobs. PAUSED - Macie started running the job but additional processing would exceed the monthly sensitive data
    discovery quota for your account or"""

    RUNNING = "RUNNING"
    PAUSED = "PAUSED"
    CANCELLED = "CANCELLED"
    COMPLETE = "COMPLETE"
    IDLE = "IDLE"
    USER_PAUSED = "USER_PAUSED"

    __str__ = str.__str__


JobStatusOrStr: TypeAlias = Annotated[JobStatus | str, open_enum_validator(JobStatus)]
