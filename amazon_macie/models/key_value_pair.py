from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KeyValuePair(SdkBaseModel):
    key: Optional[str] = UNSET
    """One part of a key-value pair that comprises a tag. A tag key is a general label that acts as a category for more
    specific tag values."""

    value: Optional[str] = UNSET
    """One part of a key-value pair that comprises a tag. A tag value acts as a descriptor for a tag key. A tag value
    can be an empty string."""


class KeyValuePairDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
