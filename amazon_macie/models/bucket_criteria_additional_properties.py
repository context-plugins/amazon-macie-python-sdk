from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BucketCriteriaAdditionalProperties(SdkBaseModel):
    eq: Optional[list[str]] = UNSET
    """The value for the property matches (equals) the specified value. If you specify multiple values, Amazon Macie
    uses OR logic to join the values."""

    gt: Optional[int] = UNSET
    """The value for the property is greater than the specified value."""

    gte: Optional[int] = UNSET
    """The value for the property is greater than or equal to the specified value."""

    lt: Optional[int] = UNSET
    """The value for the property is less than the specified value."""

    lte: Optional[int] = UNSET
    """The value for the property is less than or equal to the specified value."""

    neq: Optional[list[str]] = UNSET
    """The value for the property doesn't match (doesn't equal) the specified value. If you specify multiple values,
    Amazon Macie uses OR logic to join the values."""

    prefix: Optional[str] = UNSET
    """The name of the bucket begins with the specified value."""


class BucketCriteriaAdditionalPropertiesDict(TypedDict):
    eq: NotRequired[list[str]]
    gt: NotRequired[int]
    gte: NotRequired[int]
    lt: NotRequired[int]
    lte: NotRequired[int]
    neq: NotRequired[list[str]]
    prefix: NotRequired[str]
