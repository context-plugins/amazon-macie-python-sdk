from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetInvitationsCountResponse(SdkBaseModel):
    invitations_count: Optional[int] = Field(default=UNSET, alias="invitationsCount")
    """The total number of invitations that were received by the account, not including the currently accepted
    invitation."""


class GetInvitationsCountResponseDict(TypedDict):
    invitations_count: NotRequired[int]
