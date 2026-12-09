from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparator import ComparatorOrStr
from .search_resources_tag_criterion_pair import SearchResourcesTagCriterionPair, SearchResourcesTagCriterionPairDict


class SearchResourcesTagCriterion(SdkBaseModel):
    comparator: Optional[ComparatorOrStr] = UNSET
    """The operator to use in the condition. Valid values are EQ (equals) and NE (not equals)."""

    tag_values: Optional[list[SearchResourcesTagCriterionPair]] = Field(default=UNSET, alias="tagValues")
    """The tag keys, tag values, or tag key and value pairs to use in the condition."""


class SearchResourcesTagCriterionDict(TypedDict):
    comparator: NotRequired[ComparatorOrStr]
    tag_values: NotRequired[list[SearchResourcesTagCriterionPairDict]]
