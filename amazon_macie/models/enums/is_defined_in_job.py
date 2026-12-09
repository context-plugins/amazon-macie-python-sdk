from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IsDefinedInJob(str, Enum):
    """Specifies whether any one-time or recurring jobs are configured to analyze objects in the bucket. Possible values
    are: TRUE - The bucket is explicitly included in the bucket definition (S3BucketDefinitionForJob) for one or more
    jobs and at least one of those jobs has a status other than CANCELLED. Or the bucket matched the bucket criteria
    (S3BucketCriteriaForJob) for at least one job that previously ran. FALSE - The bucket isn't explicitly included in
    the bucket definition (S3BucketDefinitionForJob) for any jobs, all the jobs that explicitly include the bucket in
    their bucket definitions have"""

    TRUE = "TRUE"
    FALSE = "FALSE"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


IsDefinedInJobOrStr: TypeAlias = Annotated[IsDefinedInJob | str, open_enum_validator(IsDefinedInJob)]
