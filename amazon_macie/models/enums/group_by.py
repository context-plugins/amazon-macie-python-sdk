from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupBy(str, Enum):
    """The finding property to use to group the query results. Valid values are: classificationDetails.jobId - The
    unique identifier for the classification job that produced the finding. resourcesAffected.s3Bucket.name - The name
    of the S3 bucket that the finding applies to. severity.description - The severity level of the finding, such as High
    or Medium. type - The type of finding, such as Policy:IAMUser/S3BucketPublic and SensitiveData:S3Object/Personal."""

    RESOURCES_AFFECTED_S3_BUCKET_NAME = "resourcesAffected.s3Bucket.name"
    TYPE = "type"
    CLASSIFICATION_DETAILS_JOB_ID = "classificationDetails.jobId"
    SEVERITY_DESCRIPTION = "severity.description"

    __str__ = str.__str__


GroupByOrStr: TypeAlias = Annotated[GroupBy | str, open_enum_validator(GroupBy)]
