from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.is_defined_in_job import IsDefinedInJobOrStr
from .enums.is_monitored_by_job import IsMonitoredByJobOrStr


class JobDetails(SdkBaseModel):
    is_defined_in_job: Optional[IsDefinedInJobOrStr] = Field(default=UNSET, alias="isDefinedInJob")
    """Specifies whether any one-time or recurring jobs are configured to analyze objects in the bucket. Possible values
    are: TRUE - The bucket is explicitly included in the bucket definition (S3BucketDefinitionForJob) for one or more
    jobs and at least one of those jobs has a status other than CANCELLED. Or the bucket matched the bucket criteria
    (S3BucketCriteriaForJob) for at least one job that previously ran. FALSE - The bucket isn't explicitly included in
    the bucket definition (S3BucketDefinitionForJob) for any jobs, all the jobs that explicitly include the bucket in
    their bucket definitions have"""

    is_monitored_by_job: Optional[IsMonitoredByJobOrStr] = Field(default=UNSET, alias="isMonitoredByJob")
    """Specifies whether any recurring jobs are configured to analyze objects in the bucket. Possible values are: TRUE -
    The bucket is explicitly included in the bucket definition (S3BucketDefinitionForJob) for one or more recurring jobs
    or the bucket matches the bucket criteria (S3BucketCriteriaForJob) for one or more recurring jobs. At least one of
    those jobs has a status other than CANCELLED. FALSE - The bucket isn't explicitly included in the bucket definition
    (S3BucketDefinitionForJob) for any recurring jobs, the bucket doesn't match the bucket criteria
    (S3BucketCriteriaForJob) for any recurring"""

    last_job_id: Optional[str] = Field(default=UNSET, alias="lastJobId")
    """The unique identifier for the job that ran most recently and is configured to analyze objects in the bucket,
    either the latest run of a recurring job or the only run of a one-time job. This value is typically null if the
    value for the isDefinedInJob property is FALSE or UNKNOWN."""

    last_job_run_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastJobRunTime")
    """The date and time, in UTC and extended ISO 8601 format, when the job (lastJobId) started. If the job is a
    recurring job, this value indicates when the most recent run started. This value is typically null if the value for
    the isDefinedInJob property is FALSE or UNKNOWN."""


class JobDetailsDict(TypedDict):
    is_defined_in_job: NotRequired[IsDefinedInJobOrStr]
    is_monitored_by_job: NotRequired[IsMonitoredByJobOrStr]
    last_job_id: NotRequired[str]
    last_job_run_time: NotRequired[RFC3339DateTime]
