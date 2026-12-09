from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_resources_simple_criterion import SearchResourcesSimpleCriterion, SearchResourcesSimpleCriterionDict
from .search_resources_tag_criterion import SearchResourcesTagCriterion, SearchResourcesTagCriterionDict


class SearchResourcesCriteria(SdkBaseModel):
    simple_criterion: Optional[SearchResourcesSimpleCriterion] = Field(default=UNSET, alias="simpleCriterion")
    tag_criterion: Optional[SearchResourcesTagCriterion] = Field(default=UNSET, alias="tagCriterion")


class SearchResourcesCriteriaDict(TypedDict):
    simple_criterion: NotRequired[SearchResourcesSimpleCriterionDict]
    tag_criterion: NotRequired[SearchResourcesTagCriterionDict]
