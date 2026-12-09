from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CriterionAdditionalProperties(SdkBaseModel):
    eq: Optional[list[str]] = UNSET
    """The value for the property matches (equals) the specified value. If you specify multiple values, Macie uses OR
    logic to join the values."""

    eq_exact_match: Optional[list[str]] = Field(default=UNSET, alias="eqExactMatch")
    """The value for the property exclusively matches (equals an exact match for) all the specified values. If you
    specify multiple values, Amazon Macie uses AND logic to join the values. You can use this operator with the
    following properties: customDataIdentifiers.detections.arn, customDataIdentifiers.detections.name,
    resourcesAffected.s3Bucket.tags.key, resourcesAffected.s3Bucket.tags.value, resourcesAffected.s3Object.tags.key,
    resourcesAffected.s3Object.tags.value, sensitiveData.category, and sensitiveData.detections.type."""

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
    Macie uses OR logic to join the values."""


class CriterionAdditionalPropertiesDict(TypedDict):
    eq: NotRequired[list[str]]
    eq_exact_match: NotRequired[list[str]]
    gt: NotRequired[int]
    gte: NotRequired[int]
    lt: NotRequired[int]
    lte: NotRequired[int]
    neq: NotRequired[list[str]]
