from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagValuePair(SdkBaseModel):
    key: Optional[str] = UNSET
    """The value for the tag key to use in the condition."""

    value: Optional[str] = UNSET
    """The tag value, associated with the specified tag key (key), to use in the condition. To specify only a tag key
    for a condition, specify the tag key for the key property and set this value to an empty string."""


class TagValuePairDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
