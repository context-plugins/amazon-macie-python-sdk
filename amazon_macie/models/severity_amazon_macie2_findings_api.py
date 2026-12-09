from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.description import DescriptionOrStr


class SeverityAmazonMacie2FindingsApi(SdkBaseModel):
    description: Optional[DescriptionOrStr] = UNSET
    """The qualitative representation of the finding's severity, ranging from Low (least severe) to High (most
    severe)."""

    score: Optional[int] = UNSET
    """The numerical representation of the finding's severity, ranging from 1 (least severe) to 3 (most severe)."""


class SeverityAmazonMacie2FindingsApiDict(TypedDict):
    description: NotRequired[DescriptionOrStr]
    score: NotRequired[int]
