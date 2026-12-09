from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.job_status_jobs_request import JobStatusJobsRequestOrStr


class JobsRequestUpdateClassificationJob(SdkBaseModel):
    job_status: JobStatusJobsRequestOrStr = Field(alias="jobStatus")
    """The new status for the job. Valid values are: CANCELLED - Stops the job permanently and cancels it. This value is
    valid only if the job's current status is IDLE, PAUSED, RUNNING, or USER_PAUSED. If you specify this value and the
    job's current status is RUNNING, Amazon Macie immediately begins to stop all processing tasks for the job. You can't
    resume or restart a job after you cancel it. RUNNING - Resumes the job. This value is valid only if the job's
    current status is USER_PAUSED. If you paused the job while it was actively running and you specify this value less
    than 30 days after you paused"""


class JobsRequestUpdateClassificationJobDict(TypedDict):
    job_status: JobStatusJobsRequestOrStr
