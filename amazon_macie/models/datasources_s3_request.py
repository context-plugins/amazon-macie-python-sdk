from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bucket_criteria_additional_properties import (
    BucketCriteriaAdditionalProperties,
    BucketCriteriaAdditionalPropertiesDict,
)
from .bucket_sort_criteria import BucketSortCriteria, BucketSortCriteriaDict


class DatasourcesS3Request(SdkBaseModel):
    criteria: Optional[dict[str, BucketCriteriaAdditionalProperties]] = UNSET
    """The criteria to use to filter the query results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to include in each page of the response. The default value is 50."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken string that specifies which page of results to return in a paginated response."""

    sort_criteria: Optional[BucketSortCriteria] = Field(default=UNSET, alias="sortCriteria")


class DatasourcesS3RequestDict(TypedDict):
    criteria: NotRequired[dict[str, BucketCriteriaAdditionalPropertiesDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    sort_criteria: NotRequired[BucketSortCriteriaDict]
