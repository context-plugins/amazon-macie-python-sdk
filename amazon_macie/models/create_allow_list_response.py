from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateAllowListResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the allow list."""

    id: Optional[str] = UNSET
    """The unique identifier for the allow list."""


class CreateAllowListResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
