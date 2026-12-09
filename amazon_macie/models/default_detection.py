from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .occurrences import Occurrences, OccurrencesDict


class DefaultDetection(SdkBaseModel):
    count: Optional[int] = UNSET
    """The total number of occurrences of the type of sensitive data that was detected."""

    occurrences: Optional[Occurrences] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of sensitive data that was detected. For example, AWS_CREDENTIALS, PHONE_NUMBER, or ADDRESS."""


class DefaultDetectionDict(TypedDict):
    count: NotRequired[int]
    occurrences: NotRequired[OccurrencesDict]
    type_: NotRequired[str]
