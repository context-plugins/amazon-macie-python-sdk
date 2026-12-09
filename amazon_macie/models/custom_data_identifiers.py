from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_detection import CustomDetection, CustomDetectionDict


class CustomDataIdentifiers(SdkBaseModel):
    detections: Optional[list[CustomDetection]] = UNSET
    """The custom data identifiers that detected the data, and the number of occurrences of the data that each
    identifier detected."""

    total_count: Optional[int] = Field(default=UNSET, alias="totalCount")
    """The total number of occurrences of the data that was detected by the custom data identifiers and produced the
    finding."""


class CustomDataIdentifiersDict(TypedDict):
    detections: NotRequired[list[CustomDetectionDict]]
    total_count: NotRequired[int]
