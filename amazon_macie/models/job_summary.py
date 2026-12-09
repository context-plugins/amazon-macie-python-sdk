from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_status import JobStatusOrStr
from .enums.job_type_job_summary import JobTypeJobSummaryOrStr
from .last_run_error_status import LastRunErrorStatus, LastRunErrorStatusDict
from .s3_bucket_criteria_for_job import S3BucketCriteriaForJob, S3BucketCriteriaForJobDict
from .s3_bucket_definition_for_job import S3BucketDefinitionForJob, S3BucketDefinitionForJobDict
from .user_paused_details import UserPausedDetails, UserPausedDetailsDict


class JobSummary(SdkBaseModel):
    bucket_criteria: Optional[S3BucketCriteriaForJob] = Field(default=UNSET, alias="bucketCriteria")
    bucket_definitions: Optional[list[S3BucketDefinitionForJob]] = Field(default=UNSET, alias="bucketDefinitions")
    """An array of objects, one for each Amazon Web Services account that owns specific S3 buckets for the job to
    analyze. Each object specifies the account ID for an account and one or more buckets to analyze for that account. A
    job's definition can contain a bucketDefinitions array or a bucketCriteria object, not both."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time, in UTC and extended ISO 8601 format, when the job was created."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique identifier for the job."""

    job_status: Optional[JobStatusOrStr] = Field(default=UNSET, alias="jobStatus")
    """The current status of the job. Possible values are: CANCELLED - You cancelled the job or, if it's a one-time job,
    you paused the job and didn't resume it within 30 days. COMPLETE - For a one-time job, Amazon Macie finished
    processing the data specified for the job. This value doesn't apply to recurring jobs. IDLE - For a recurring job,
    the previous scheduled run is complete and the next scheduled run is pending. This value doesn't apply to one-time
    jobs. PAUSED - Macie started running the job but additional processing would exceed the monthly sensitive data
    discovery quota for your account or"""

    job_type: Optional[JobTypeJobSummaryOrStr] = Field(default=UNSET, alias="jobType")
    """The schedule for running the job. Possible values are: ONE_TIME - The job runs only once. SCHEDULED - The job
    runs on a daily, weekly, or monthly basis."""

    last_run_error_status: Optional[LastRunErrorStatus] = Field(default=UNSET, alias="lastRunErrorStatus")
    name: Optional[str] = UNSET
    """The custom name of the job."""

    user_paused_details: Optional[UserPausedDetails] = Field(default=UNSET, alias="userPausedDetails")


class JobSummaryDict(TypedDict):
    bucket_criteria: NotRequired[S3BucketCriteriaForJobDict]
    bucket_definitions: NotRequired[list[S3BucketDefinitionForJobDict]]
    created_at: NotRequired[RFC3339DateTime]
    job_id: NotRequired[str]
    job_status: NotRequired[JobStatusOrStr]
    job_type: NotRequired[JobTypeJobSummaryOrStr]
    last_run_error_status: NotRequired[LastRunErrorStatusDict]
    name: NotRequired[str]
    user_paused_details: NotRequired[UserPausedDetailsDict]
