from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IsMonitoredByJob(str, Enum):
    """Specifies whether any recurring jobs are configured to analyze objects in the bucket. Possible values are: TRUE -
    The bucket is explicitly included in the bucket definition (S3BucketDefinitionForJob) for one or more recurring jobs
    or the bucket matches the bucket criteria (S3BucketCriteriaForJob) for one or more recurring jobs. At least one of
    those jobs has a status other than CANCELLED. FALSE - The bucket isn't explicitly included in the bucket definition
    (S3BucketDefinitionForJob) for any recurring jobs, the bucket doesn't match the bucket criteria
    (S3BucketCriteriaForJob) for any recurring"""

    TRUE = "TRUE"
    FALSE = "FALSE"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


IsMonitoredByJobOrStr: TypeAlias = Annotated[IsMonitoredByJob | str, open_enum_validator(IsMonitoredByJob)]
