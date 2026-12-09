from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.job_type_jobs_request import JobTypeJobsRequestOrStr
from .enums.managed_data_identifier_selector_jobs_request import ManagedDataIdentifierSelectorJobsRequestOrStr
from .job_schedule_frequency import JobScheduleFrequency, JobScheduleFrequencyDict
from .s3_job_definition import S3JobDefinition, S3JobDefinitionDict


class JobsRequest(SdkBaseModel):
    allow_list_ids: Optional[list[str]] = Field(default=UNSET, alias="allowListIds")
    """An array of unique identifiers, one for each allow list for the job to use when it analyzes data."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive token that you provide to ensure the idempotency of the request."""

    custom_data_identifier_ids: Optional[list[str]] = Field(default=UNSET, alias="customDataIdentifierIds")
    """An array of unique identifiers, one for each custom data identifier for the job to use when it analyzes data. To
    use only managed data identifiers, don't specify a value for this property and specify a value other than NONE for
    the managedDataIdentifierSelector property."""

    description: Optional[str] = UNSET
    """A custom description of the job. The description can contain as many as 200 characters."""

    initial_run: Optional[bool] = Field(default=UNSET, alias="initialRun")
    """For a recurring job, specifies whether to analyze all existing, eligible objects immediately after the job is
    created (true). To analyze only those objects that are created or changed after you create the job and before the
    job's first scheduled run, set this value to false. If you configure the job to run only once, don't specify a value
    for this property."""

    job_type: JobTypeJobsRequestOrStr = Field(alias="jobType")
    """The schedule for running the job. Valid values are: ONE_TIME - Run the job only once. If you specify this value,
    don't specify a value for the scheduleFrequency property. SCHEDULED - Run the job on a daily, weekly, or monthly
    basis. If you specify this value, use the scheduleFrequency property to specify the recurrence pattern for the
    job."""

    managed_data_identifier_ids: Optional[list[str]] = Field(default=UNSET, alias="managedDataIdentifierIds")
    """An array of unique identifiers, one for each managed data identifier for the job to include (use) or exclude (not
    use) when it analyzes data. Inclusion or exclusion depends on the managed data identifier selection type that you
    specify for the job (managedDataIdentifierSelector). To retrieve a list of valid values for this property, use the
    ListManagedDataIdentifiers operation."""

    managed_data_identifier_selector: Optional[ManagedDataIdentifierSelectorJobsRequestOrStr] = Field(
        default=UNSET, alias="managedDataIdentifierSelector"
    )
    """The selection type to apply when determining which managed data identifiers the job uses to analyze data. Valid
    values are: ALL - Use all managed data identifiers. If you specify this value, don't specify any values for the
    managedDataIdentifierIds property. EXCLUDE - Use all managed data identifiers except the ones specified by the
    managedDataIdentifierIds property. INCLUDE - Use only the managed data identifiers specified by the
    managedDataIdentifierIds property. NONE - Don't use any managed data identifiers. If you specify this value, specify
    at least one value for the customDataIdentifierI"""

    name: str
    """A custom name for the job. The name can contain as many as 500 characters."""

    s3_job_definition: S3JobDefinition = Field(alias="s3JobDefinition")
    sampling_percentage: Optional[int] = Field(default=UNSET, alias="samplingPercentage")
    """The sampling depth, as a percentage, for the job to apply when processing objects. This value determines the
    percentage of eligible objects that the job analyzes. If this value is less than 100, Amazon Macie selects the
    objects to analyze at random, up to the specified percentage, and analyzes all the data in those objects."""

    schedule_frequency: Optional[JobScheduleFrequency] = Field(default=UNSET, alias="scheduleFrequency")
    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that specifies the tags to associate with the job. A job can have a maximum of 50 tags.
    Each tag consists of a tag key and an associated tag value. The maximum length of a tag key is 128 characters. The
    maximum length of a tag value is 256 characters."""


class JobsRequestDict(TypedDict):
    allow_list_ids: NotRequired[list[str]]
    client_token: str
    custom_data_identifier_ids: NotRequired[list[str]]
    description: NotRequired[str]
    initial_run: NotRequired[bool]
    job_type: JobTypeJobsRequestOrStr
    managed_data_identifier_ids: NotRequired[list[str]]
    managed_data_identifier_selector: NotRequired[ManagedDataIdentifierSelectorJobsRequestOrStr]
    name: str
    s3_job_definition: S3JobDefinitionDict
    sampling_percentage: NotRequired[int]
    schedule_frequency: NotRequired[JobScheduleFrequencyDict]
    tags: NotRequired[dict[str, str]]
