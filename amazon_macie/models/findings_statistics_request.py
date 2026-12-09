from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.group_by import GroupByOrStr
from .finding_criteria import FindingCriteria, FindingCriteriaDict
from .finding_statistics_sort_criteria import FindingStatisticsSortCriteria, FindingStatisticsSortCriteriaDict


class FindingsStatisticsRequest(SdkBaseModel):
    finding_criteria: Optional[FindingCriteria] = Field(default=UNSET, alias="findingCriteria")
    group_by: GroupByOrStr = Field(alias="groupBy")
    """The finding property to use to group the query results. Valid values are: classificationDetails.jobId - The
    unique identifier for the classification job that produced the finding. resourcesAffected.s3Bucket.name - The name
    of the S3 bucket that the finding applies to. severity.description - The severity level of the finding, such as High
    or Medium. type - The type of finding, such as Policy:IAMUser/S3BucketPublic and SensitiveData:S3Object/Personal."""

    size: Optional[int] = UNSET
    """The maximum number of items to include in each page of the response."""

    sort_criteria: Optional[FindingStatisticsSortCriteria] = Field(default=UNSET, alias="sortCriteria")


class FindingsStatisticsRequestDict(TypedDict):
    finding_criteria: NotRequired[FindingCriteriaDict]
    group_by: GroupByOrStr
    size: NotRequired[int]
    sort_criteria: NotRequired[FindingStatisticsSortCriteriaDict]
