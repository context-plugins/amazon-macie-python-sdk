from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detection import Detection, DetectionDict


class ListResourceProfileDetectionsResponse(SdkBaseModel):
    detections: Optional[list[Detection]] = UNSET
    """An array of objects, one for each type of sensitive data that Amazon Macie found in the bucket. Each object
    reports the number of occurrences of the specified type and provides information about the custom data identifier or
    managed data identifier that detected the data."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class ListResourceProfileDetectionsResponseDict(TypedDict):
    detections: NotRequired[list[DetectionDict]]
    next_token: NotRequired[str]
