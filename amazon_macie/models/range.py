from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Range(SdkBaseModel):
    end: Optional[int] = UNSET
    """The number of lines from the beginning of the file to the end of the sensitive data."""

    start: Optional[int] = UNSET
    """The number of lines from the beginning of the file to the beginning of the sensitive data."""

    start_column: Optional[int] = Field(default=UNSET, alias="startColumn")
    """The number of characters, with spaces and starting from 1, from the beginning of the first line that contains the
    sensitive data (start) to the beginning of the sensitive data."""


class RangeDict(TypedDict):
    end: NotRequired[int]
    start: NotRequired[int]
    start_column: NotRequired[int]
