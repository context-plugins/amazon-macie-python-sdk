from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SearchResourcesTagCriterionPair(SdkBaseModel):
    key: Optional[str] = UNSET
    """The value for the tag key to use in the condition."""

    value: Optional[str] = UNSET
    """The tag value to use in the condition."""


class SearchResourcesTagCriterionPairDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
