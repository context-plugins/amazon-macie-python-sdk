from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateFindingsFilterResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the filter that was updated."""

    id: Optional[str] = UNSET
    """The unique identifier for the filter that was updated."""


class UpdateFindingsFilterResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
