from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_resources_bucket_criteria import SearchResourcesBucketCriteria, SearchResourcesBucketCriteriaDict
from .search_resources_sort_criteria import SearchResourcesSortCriteria, SearchResourcesSortCriteriaDict


class DatasourcesSearchResourcesRequest(SdkBaseModel):
    bucket_criteria: Optional[SearchResourcesBucketCriteria] = Field(default=UNSET, alias="bucketCriteria")
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to include in each page of the response. The default value is 50."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken string that specifies which page of results to return in a paginated response."""

    sort_criteria: Optional[SearchResourcesSortCriteria] = Field(default=UNSET, alias="sortCriteria")


class DatasourcesSearchResourcesRequestDict(TypedDict):
    bucket_criteria: NotRequired[SearchResourcesBucketCriteriaDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    sort_criteria: NotRequired[SearchResourcesSortCriteriaDict]
