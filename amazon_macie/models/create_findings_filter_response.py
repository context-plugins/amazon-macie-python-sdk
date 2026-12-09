from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateFindingsFilterResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the filter that was created."""

    id: Optional[str] = UNSET
    """The unique identifier for the filter that was created."""


class CreateFindingsFilterResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
