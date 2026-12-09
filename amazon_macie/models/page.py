from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .range import Range, RangeDict


class Page(SdkBaseModel):
    line_range: Optional[Range] = Field(default=UNSET, alias="lineRange")
    offset_range: Optional[Range] = Field(default=UNSET, alias="offsetRange")
    page_number: Optional[int] = Field(default=UNSET, alias="pageNumber")
    """The page number of the page that contains the sensitive data."""


class PageDict(TypedDict):
    line_range: NotRequired[RangeDict]
    offset_range: NotRequired[RangeDict]
    page_number: NotRequired[int]
