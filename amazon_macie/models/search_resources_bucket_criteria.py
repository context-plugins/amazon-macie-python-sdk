from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_resources_criteria_block import SearchResourcesCriteriaBlock, SearchResourcesCriteriaBlockDict


class SearchResourcesBucketCriteria(SdkBaseModel):
    excludes: Optional[SearchResourcesCriteriaBlock] = UNSET
    includes: Optional[SearchResourcesCriteriaBlock] = UNSET


class SearchResourcesBucketCriteriaDict(TypedDict):
    excludes: NotRequired[SearchResourcesCriteriaBlockDict]
    includes: NotRequired[SearchResourcesCriteriaBlockDict]
