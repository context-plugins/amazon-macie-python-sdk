from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .resource_statistics import ResourceStatistics, ResourceStatisticsDict


class GetResourceProfileResponse(SdkBaseModel):
    profile_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="profileUpdatedAt")
    """The date and time, in UTC and extended ISO 8601 format, when Amazon Macie most recently recalculated sensitive
    data discovery statistics and details for the bucket. If the bucket's sensitivity score is calculated automatically,
    this includes the score."""

    sensitivity_score: Optional[int] = Field(default=UNSET, alias="sensitivityScore")
    """The current sensitivity score for the bucket, ranging from -1 (classification error) to 100 (sensitive). By
    default, this score is calculated automatically based on the amount of data that Amazon Macie has analyzed in the
    bucket and the amount of sensitive data that Macie has found in the bucket."""

    sensitivity_score_overridden: Optional[bool] = Field(default=UNSET, alias="sensitivityScoreOverridden")
    """Specifies whether the bucket's current sensitivity score was set manually. If this value is true, the score was
    manually changed to 100. If this value is false, the score was calculated automatically by Amazon Macie."""

    statistics: Optional[ResourceStatistics] = UNSET


class GetResourceProfileResponseDict(TypedDict):
    profile_updated_at: NotRequired[RFC3339DateTime]
    sensitivity_score: NotRequired[int]
    sensitivity_score_overridden: NotRequired[bool]
    statistics: NotRequired[ResourceStatisticsDict]
