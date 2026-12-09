from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.relationship_status import RelationshipStatusOrStr


class Invitation(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID for the account that sent the invitation."""

    invitation_id: Optional[str] = Field(default=UNSET, alias="invitationId")
    """The unique identifier for the invitation."""

    invited_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="invitedAt")
    """The date and time, in UTC and extended ISO 8601 format, when the invitation was sent."""

    relationship_status: Optional[RelationshipStatusOrStr] = Field(default=UNSET, alias="relationshipStatus")
    """The status of the relationship between the account that sent the invitation and the account that received the
    invitation."""


class InvitationDict(TypedDict):
    account_id: NotRequired[str]
    invitation_id: NotRequired[str]
    invited_at: NotRequired[RFC3339DateTime]
    relationship_status: NotRequired[RelationshipStatusOrStr]
