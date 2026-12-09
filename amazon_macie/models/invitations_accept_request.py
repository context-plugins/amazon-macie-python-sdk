from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvitationsAcceptRequest(SdkBaseModel):
    administrator_account_id: Optional[str] = Field(default=UNSET, alias="administratorAccountId")
    """The Amazon Web Services account ID for the account that sent the invitation."""

    invitation_id: str = Field(alias="invitationId")
    """The unique identifier for the invitation to accept."""

    master_account: Optional[str] = Field(default=UNSET, alias="masterAccount")
    """(Deprecated) The Amazon Web Services account ID for the account that sent the invitation. This property has been
    replaced by the administratorAccountId property and is retained only for backward compatibility."""


class InvitationsAcceptRequestDict(TypedDict):
    administrator_account_id: NotRequired[str]
    invitation_id: str
    master_account: NotRequired[str]
