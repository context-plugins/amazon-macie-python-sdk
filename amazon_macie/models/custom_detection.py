from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .occurrences import Occurrences, OccurrencesDict


class CustomDetection(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The unique identifier for the custom data identifier."""

    count: Optional[int] = UNSET
    """The total number of occurrences of the sensitive data that the custom data identifier detected."""

    name: Optional[str] = UNSET
    """The name of the custom data identifier."""

    occurrences: Optional[Occurrences] = UNSET


class CustomDetectionDict(TypedDict):
    arn: NotRequired[str]
    count: NotRequired[int]
    name: NotRequired[str]
    occurrences: NotRequired[OccurrencesDict]
