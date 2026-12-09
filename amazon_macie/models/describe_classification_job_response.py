from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_status import JobStatusOrStr
from .enums.job_type import JobTypeOrStr
from .enums.managed_data_identifier_selector import ManagedDataIdentifierSelectorOrStr
from .job_schedule_frequency import JobScheduleFrequency, JobScheduleFrequencyDict
from .last_run_error_status import LastRunErrorStatus, LastRunErrorStatusDict
from .s3_job_definition import S3JobDefinition, S3JobDefinitionDict
from .statistics import Statistics, StatisticsDict
from .user_paused_details import UserPausedDetails, UserPausedDetailsDict


class DescribeClassificationJobResponse(SdkBaseModel):
    allow_list_ids: Optional[list[str]] = Field(default=UNSET, alias="allowListIds")
    """An array of unique identifiers, one for each allow list that the job is configured to use when it analyzes
    data."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The token that was provided to ensure the idempotency of the request to create the job."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time, in UTC and extended ISO 8601 format, when the job was created."""

    custom_data_identifier_ids: Optional[list[str]] = Field(default=UNSET, alias="customDataIdentifierIds")
    """An array of unique identifiers, one for each custom data identifier that the job is configured to use when it
    analyzes data. This value is null if the job is configured to use only managed data identifiers to analyze data."""

    description: Optional[str] = UNSET
    """The custom description of the job."""

    initial_run: Optional[bool] = Field(default=UNSET, alias="initialRun")
    """For a recurring job, specifies whether you configured the job to analyze all existing, eligible objects
    immediately after the job was created (true). If you configured the job to analyze only those objects that were
    created or changed after the job was created and before the job's first scheduled run, this value is false. This
    value is also false for a one-time job."""

    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    """The Amazon Resource Name (ARN) of the job."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique identifier for the job."""

    job_status: Optional[JobStatusOrStr] = Field(default=UNSET, alias="jobStatus")
    """The current status of the job. Possible values are: CANCELLED - You cancelled the job or, if it's a one-time job,
    you paused the job and didn't resume it within 30 days. COMPLETE - For a one-time job, Amazon Macie finished
    processing the data specified for the job. This value doesn't apply to recurring jobs. IDLE - For a recurring job,
    the previous scheduled run is complete and the next scheduled run is pending. This value doesn't apply to one-time
    jobs. PAUSED - Macie started running the job but additional processing would exceed the monthly sensitive data
    discovery quota for your account or"""

    job_type: Optional[JobTypeOrStr] = Field(default=UNSET, alias="jobType")
    """The schedule for running the job. Possible values are: ONE_TIME - The job runs only once. SCHEDULED - The job
    runs on a daily, weekly, or monthly basis. The scheduleFrequency property indicates the recurrence pattern for the
    job."""

    last_run_error_status: Optional[LastRunErrorStatus] = Field(default=UNSET, alias="lastRunErrorStatus")
    last_run_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRunTime")
    """The date and time, in UTC and extended ISO 8601 format, when the job started. If the job is a recurring job, this
    value indicates when the most recent run started or, if the job hasn't run yet, when the job was created."""

    managed_data_identifier_ids: Optional[list[str]] = Field(default=UNSET, alias="managedDataIdentifierIds")
    """An array of unique identifiers, one for each managed data identifier that the job is explicitly configured to
    include (use) or exclude (not use) when it analyzes data. Inclusion or exclusion depends on the managed data
    identifier selection type specified for the job (managedDataIdentifierSelector).This value is null if the job's
    managed data identifier selection type is ALL, NONE, or RECOMMENDED."""

    managed_data_identifier_selector: Optional[ManagedDataIdentifierSelectorOrStr] = Field(
        default=UNSET, alias="managedDataIdentifierSelector"
    )
    """The selection type that determines which managed data identifiers the job uses when it analyzes data. Possible
    values are: ALL - Use all managed data identifiers. EXCLUDE - Use all managed data identifiers except the ones
    specified by the managedDataIdentifierIds property. INCLUDE - Use only the managed data identifiers specified by the
    managedDataIdentifierIds property. NONE - Don't use any managed data identifiers. Use only custom data identifiers
    (customDataIdentifierIds). RECOMMENDED (default) - Use the recommended set of managed data identifiers. If this
    value is null, the job uses the re"""

    name: Optional[str] = UNSET
    """The custom name of the job."""

    s3_job_definition: Optional[S3JobDefinition] = Field(default=UNSET, alias="s3JobDefinition")
    sampling_percentage: Optional[int] = Field(default=UNSET, alias="samplingPercentage")
    """The sampling depth, as a percentage, that determines the percentage of eligible objects that the job analyzes."""

    schedule_frequency: Optional[JobScheduleFrequency] = Field(default=UNSET, alias="scheduleFrequency")
    statistics: Optional[Statistics] = UNSET
    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that specifies which tags (keys and values) are associated with the job."""

    user_paused_details: Optional[UserPausedDetails] = Field(default=UNSET, alias="userPausedDetails")


class DescribeClassificationJobResponseDict(TypedDict):
    allow_list_ids: NotRequired[list[str]]
    client_token: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    custom_data_identifier_ids: NotRequired[list[str]]
    description: NotRequired[str]
    initial_run: NotRequired[bool]
    job_arn: NotRequired[str]
    job_id: NotRequired[str]
    job_status: NotRequired[JobStatusOrStr]
    job_type: NotRequired[JobTypeOrStr]
    last_run_error_status: NotRequired[LastRunErrorStatusDict]
    last_run_time: NotRequired[RFC3339DateTime]
    managed_data_identifier_ids: NotRequired[list[str]]
    managed_data_identifier_selector: NotRequired[ManagedDataIdentifierSelectorOrStr]
    name: NotRequired[str]
    s3_job_definition: NotRequired[S3JobDefinitionDict]
    sampling_percentage: NotRequired[int]
    schedule_frequency: NotRequired[JobScheduleFrequencyDict]
    statistics: NotRequired[StatisticsDict]
    tags: NotRequired[dict[str, str]]
    user_paused_details: NotRequired[UserPausedDetailsDict]
