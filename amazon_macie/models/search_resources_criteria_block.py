from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_resources_criteria import SearchResourcesCriteria, SearchResourcesCriteriaDict


class SearchResourcesCriteriaBlock(SdkBaseModel):
    and_: Optional[list[SearchResourcesCriteria]] = Field(default=UNSET, alias="and")
    """An array of objects, one for each property- or tag-based condition that includes or excludes resources from the
    query results. If you specify more than one condition, Amazon Macie uses AND logic to join the conditions."""


class SearchResourcesCriteriaBlockDict(TypedDict):
    and_: NotRequired[list[SearchResourcesCriteriaDict]]
