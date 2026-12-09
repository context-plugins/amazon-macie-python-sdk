from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .allow_list_criteria import AllowListCriteria, AllowListCriteriaDict


class AllowListsRequestUpdateAllowList(SdkBaseModel):
    criteria: AllowListCriteria
    description: Optional[str] = UNSET
    """A custom description of the allow list. The description can contain as many as 512 characters."""

    name: str
    """A custom name for the allow list. The name can contain as many as 128 characters."""


class AllowListsRequestUpdateAllowListDict(TypedDict):
    criteria: AllowListCriteriaDict
    description: NotRequired[str]
    name: str
