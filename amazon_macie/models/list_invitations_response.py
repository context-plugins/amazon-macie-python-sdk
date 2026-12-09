from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invitation import Invitation, InvitationDict


class ListInvitationsResponse(SdkBaseModel):
    invitations: Optional[list[Invitation]] = UNSET
    """An array of objects, one for each invitation that was received by the account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class ListInvitationsResponseDict(TypedDict):
    invitations: NotRequired[list[InvitationDict]]
    next_token: NotRequired[str]
