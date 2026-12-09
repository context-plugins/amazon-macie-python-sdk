from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetectedDataDetails(SdkBaseModel):
    value: str
    """An occurrence of the specified type of sensitive data. Each occurrence contains 1-128 characters."""


class DetectedDataDetailsDict(TypedDict):
    value: str
