from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_criteria import FindingCriteria, FindingCriteriaDict
from .sort_criteria import SortCriteria, SortCriteriaDict


class FindingsRequest(SdkBaseModel):
    finding_criteria: Optional[FindingCriteria] = Field(default=UNSET, alias="findingCriteria")
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to include in each page of the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken string that specifies which page of results to return in a paginated response."""

    sort_criteria: Optional[SortCriteria] = Field(default=UNSET, alias="sortCriteria")


class FindingsRequestDict(TypedDict):
    finding_criteria: NotRequired[FindingCriteriaDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    sort_criteria: NotRequired[SortCriteriaDict]
