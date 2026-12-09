from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_jobs_filter_criteria import ListJobsFilterCriteria, ListJobsFilterCriteriaDict
from .list_jobs_sort_criteria import ListJobsSortCriteria, ListJobsSortCriteriaDict


class JobsListRequest(SdkBaseModel):
    filter_criteria: Optional[ListJobsFilterCriteria] = Field(default=UNSET, alias="filterCriteria")
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to include in each page of the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken string that specifies which page of results to return in a paginated response."""

    sort_criteria: Optional[ListJobsSortCriteria] = Field(default=UNSET, alias="sortCriteria")


class JobsListRequestDict(TypedDict):
    filter_criteria: NotRequired[ListJobsFilterCriteriaDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    sort_criteria: NotRequired[ListJobsSortCriteriaDict]
