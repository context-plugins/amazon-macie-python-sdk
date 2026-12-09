from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateMemberResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the account that was associated with the administrator account."""


class CreateMemberResponseDict(TypedDict):
    arn: NotRequired[str]
