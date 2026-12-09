from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sort_criteria import SortCriteria, SortCriteriaDict


class FindingsDescribeRequest(SdkBaseModel):
    finding_ids: list[str] = Field(alias="findingIds")
    """An array of strings that lists the unique identifiers for the findings to retrieve. You can specify as many as 50
    unique identifiers in this array."""

    sort_criteria: Optional[SortCriteria] = Field(default=UNSET, alias="sortCriteria")


class FindingsDescribeRequestDict(TypedDict):
    finding_ids: list[str]
    sort_criteria: NotRequired[SortCriteriaDict]
