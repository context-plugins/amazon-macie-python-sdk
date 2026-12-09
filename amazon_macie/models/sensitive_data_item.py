from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .default_detection import DefaultDetection, DefaultDetectionDict
from .enums.category import CategoryOrStr


class SensitiveDataItem(SdkBaseModel):
    category: Optional[CategoryOrStr] = UNSET
    """The category of sensitive data that was detected. For example: CREDENTIALS, for credentials data such as private
    keys or Amazon Web Services secret access keys; FINANCIAL_INFORMATION, for financial data such as credit card
    numbers; or, PERSONAL_INFORMATION, for personal health information, such as health insurance identification numbers,
    or personally identifiable information, such as passport numbers."""

    detections: Optional[list[DefaultDetection]] = UNSET
    """An array of objects, one for each type of sensitive data that was detected. Each object reports the number of
    occurrences of a specific type of sensitive data that was detected, and the location of up to 15 of those
    occurrences."""

    total_count: Optional[int] = Field(default=UNSET, alias="totalCount")
    """The total number of occurrences of the sensitive data that was detected."""


class SensitiveDataItemDict(TypedDict):
    category: NotRequired[CategoryOrStr]
    detections: NotRequired[list[DefaultDetectionDict]]
    total_count: NotRequired[int]
